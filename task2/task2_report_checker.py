import os
import pandas as pd


# --------------------------------------------------
# 1. Set the folder containing all input files
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# --------------------------------------------------
# 2. Load input files
# --------------------------------------------------

draft_reports = pd.read_csv(
    os.path.join(BASE_DIR, "draft_reports.csv")
)

annotations = pd.read_csv(
    os.path.join(BASE_DIR, "variant_annotation.tsv"),
    sep="\t"
)

preferred_transcripts = pd.read_csv(
    os.path.join(BASE_DIR, "preferred_transcripts.tsv"),
    sep="\t"
)

gene_symbols = pd.read_csv(
    os.path.join(BASE_DIR, "gene_symbols.tsv"),
    sep="\t"
)

print("Input files loaded successfully!")


# --------------------------------------------------
# 3. Read patient VCF files
# --------------------------------------------------

def read_vcf(patient_id):

    filename = os.path.join(BASE_DIR, f"{patient_id}.vcf")

    variants = []

    with open(filename, "r") as file:

        for line in file:

            if line.startswith("#"):
                continue

            columns = line.strip().split("\t")

            chrom = columns[0]
            pos = int(columns[1])
            ref = columns[3]
            alt = columns[4]

            format_fields = columns[8].split(":")
            sample_fields = columns[9].split(":")

            format_data = dict(zip(format_fields, sample_fields))

            genotype = format_data.get("GT", "")
            allele_depth = format_data.get("AD", "")

            if allele_depth in ("", "."):
                ad_values = []
            else:
                ad_values = [int(x) for x in allele_depth.split(",")]

            variants.append({
                "chrom": chrom,
                "pos": pos,
                "ref": ref,
                "alt": alt,
                "genotype": genotype,
                "AD": ad_values
            })

    return variants


# Load all patient VCF files

all_variants = {}

for patient_id in draft_reports["patient_id"].unique():

    all_variants[patient_id] = read_vcf(patient_id)


# --------------------------------------------------
# 4. Find the reported variant in the patient's VCF
# --------------------------------------------------

def find_variant(patient_id, chrom, pos, ref, alt):

    patient_variants = all_variants.get(patient_id, [])

    for variant in patient_variants:

        if (
            variant["chrom"] == chrom
            and variant["pos"] == int(pos)
            and variant["ref"] == ref
        ):

            alt_list = variant["alt"].split(",")

            if alt in alt_list:
                return variant

    return None


# --------------------------------------------------
# 5. Calculate allele fraction
# --------------------------------------------------

def calculate_allele_fraction(ad_values, allele_index):

    if not ad_values:
        return None

    total_depth = sum(ad_values)

    if total_depth == 0:
        return None

    if allele_index >= len(ad_values):
        return None

    alternate_depth = ad_values[allele_index]

    return (alternate_depth / total_depth) * 100


def get_reported_allele_fraction(variant, reported_alt):

    alt_list = variant["alt"].split(",")

    if reported_alt not in alt_list:
        return None

    allele_index = alt_list.index(reported_alt) + 1

    return calculate_allele_fraction(
        variant["AD"],
        allele_index
    )


# --------------------------------------------------
# 6. Check zygosity
# --------------------------------------------------

def get_zygosity(variant, reported_alt):

    alt_list = variant["alt"].split(",")

    if reported_alt not in alt_list:
        return None

    allele_index = alt_list.index(reported_alt) + 1

    genotype = variant["genotype"]

    genotype_parts = genotype.replace("|", "/").split("/")

    try:
        genotype_numbers = [int(x) for x in genotype_parts]
    except ValueError:
        return None

    if len(genotype_numbers) != 2:
        return None

    copies = genotype_numbers.count(allele_index)

    if copies == 2:
        return "homozygous"

    if copies == 1:
        return "heterozygous"

    return None


# --------------------------------------------------
# 7. Convert old gene symbols to approved symbols
# --------------------------------------------------

def get_approved_gene(gene):

    for _, row in gene_symbols.iterrows():

        approved = str(row.iloc[0])
        previous = str(row.iloc[1])

        previous_list = previous.replace(";", ",").split(",")

        previous_list = [
            item.strip()
            for item in previous_list
        ]

        if gene == approved or gene in previous_list:
            return approved

    return gene


# --------------------------------------------------
# 8. Get preferred transcript
# --------------------------------------------------

def get_preferred_transcript(gene):

    approved_gene = get_approved_gene(gene)

    for _, row in preferred_transcripts.iterrows():

        if row.iloc[0] == approved_gene:
            return row.iloc[1]

    return None


# --------------------------------------------------
# 9. Check transcript and variant annotation
# --------------------------------------------------

def check_annotation(report):

    approved_gene = get_approved_gene(report["gene"])

    matching_rows = annotations[
        (annotations["gene"] == approved_gene) &
        (annotations["chrom"] == report["chrom"]) &
        (annotations["pos_grch38"] == int(report["pos"])) &
        (annotations["ref"] == report["ref"]) &
        (annotations["alt"] == report["alt"]) &
        (annotations["transcript"] == report["transcript"])
    ]

    if matching_rows.empty:
        return False

    annotation_row = matching_rows.iloc[0]

    return (
        annotation_row["cdna_change"] == report["cdna_change"]
        and
        annotation_row["protein_change"] == report["protein_change"]
    )


# --------------------------------------------------
# 10. Check genome build position
# --------------------------------------------------

def check_genome_position(report):

    approved_gene = get_approved_gene(report["gene"])

    matching_rows = annotations[
        (annotations["gene"] == approved_gene) &
        (annotations["chrom"] == report["chrom"]) &
        (annotations["ref"] == report["ref"]) &
        (annotations["alt"] == report["alt"])
    ]

    # If no matching annotation is available,
    # the genome position cannot be verified.

    if matching_rows.empty:
        return False

    annotation_row = matching_rows.iloc[0]

    if report["genome_build"] == "GRCh38":

        expected_position = int(annotation_row["pos_grch38"])

    elif report["genome_build"] == "GRCh37":

        expected_position = int(annotation_row["pos_grch37"])

    else:
        return False

    return int(report["pos"]) == expected_position


# --------------------------------------------------
# 11. Validate every draft report row
# --------------------------------------------------

results = []

for _, report in draft_reports.iterrows():

    issues = []
    evidence = []

    patient_id = report["patient_id"]
    gene = report["gene"]
    approved_gene = get_approved_gene(gene)

    # Check gene symbol

    if gene != approved_gene:

        issues.append("WARNING")

        evidence.append(
            f"Old gene symbol {gene}; "
            f"approved symbol is {approved_gene}"
        )

    # Check variant in patient VCF

    variant = find_variant(
        patient_id,
        report["chrom"],
        report["pos"],
        report["ref"],
        report["alt"]
    )

    if variant is None:

        issues.append("BLOCK")

        evidence.append(
            "Variant not found at the reported position "
            "in patient VCF"
        )

    else:

        # Check allele fraction

        calculated_af = get_reported_allele_fraction(
            variant,
            report["alt"]
        )

        if calculated_af is not None:

            reported_af = float(report["allele_fraction_pct"])

            if round(calculated_af) != round(reported_af):

                issues.append("BLOCK")

                evidence.append(
                    f"Allele fraction mismatch: "
                    f"reported {reported_af}%, "
                    f"calculated {calculated_af:.1f}%"
                )

        # Check zygosity

        calculated_zygosity = get_zygosity(
            variant,
            report["alt"]
        )

        if (
            calculated_zygosity is not None
            and calculated_zygosity != report["zygosity"]
        ):

            issues.append("BLOCK")

            evidence.append(
                f"Zygosity mismatch: "
                f"reported {report['zygosity']}, "
                f"calculated {calculated_zygosity}"
            )

    # Check preferred transcript

    preferred_transcript = get_preferred_transcript(gene)

    if (
        preferred_transcript is not None
        and report["transcript"] != preferred_transcript
    ):

        issues.append("BLOCK")

        evidence.append(
            f"Transcript mismatch: reported "
            f"{report['transcript']}, preferred "
            f"transcript is {preferred_transcript}"
        )

    # Check cDNA and protein annotation

    annotation_match = check_annotation(report)

    if not annotation_match:

        issues.append("BLOCK")

        evidence.append(
            "Transcript, cDNA or protein annotation "
            "does not match source"
        )

    # Check genome build position

    position_match = check_genome_position(report)

    if not position_match:

        issues.append("BLOCK")

        matching_annotation = annotations[
            (annotations["gene"] == approved_gene) &
            (annotations["chrom"] == report["chrom"]) &
            (annotations["ref"] == report["ref"]) &
            (annotations["alt"] == report["alt"])
        ]

        if not matching_annotation.empty:

            annotation_row = matching_annotation.iloc[0]

            if report["genome_build"] == "GRCh38":

                expected_position = annotation_row["pos_grch38"]
                other_position = annotation_row["pos_grch37"]

            else:

                expected_position = annotation_row["pos_grch37"]
                other_position = annotation_row["pos_grch38"]

            evidence.append(
                f"Reported {report['genome_build']} position: "
                f"{report['pos']}; expected position: "
                f"{expected_position}; other build position: "
                f"{other_position}"
            )

        else:

            evidence.append(
                "Genome position could not be verified"
            )

    # Final decision

    if "BLOCK" in issues:

        decision = "BLOCK"

    elif "WARNING" in issues:

        decision = "WARNING"

    else:

        decision = "PASS"

    results.append({

        "report_id": report["report_id"],
        "patient_id": patient_id,
        "gene_reported": gene,
        "approved_gene": approved_gene,
        "decision": decision,
        "evidence": "; ".join(evidence) if evidence else "All checks passed"

    })


# --------------------------------------------------
# 12. Create results DataFrame
# --------------------------------------------------

results_df = pd.DataFrame(results)


# --------------------------------------------------
# 13. Save all variant results
# --------------------------------------------------

output_file = os.path.join(
    BASE_DIR,
    "checker_results.csv"
)

results_df.to_csv(output_file, index=False)


# --------------------------------------------------
# 14. Save only BLOCK and WARNING results
# --------------------------------------------------

problem_df = results_df[
    results_df["decision"] != "PASS"
]

problem_file = os.path.join(
    BASE_DIR,
    "problem_summary.csv"
)

problem_df.to_csv(problem_file, index=False)


# --------------------------------------------------
# 15. Display final results
# --------------------------------------------------

print("\nFINAL VARIANT CHECKER RESULTS")

print(results_df.to_string(index=False))

print("\nProblem Summary")

print(problem_df.to_string(index=False))

print("\nAll results saved successfully!")

print("Full results:", output_file)

print("Problem summary:", problem_file)

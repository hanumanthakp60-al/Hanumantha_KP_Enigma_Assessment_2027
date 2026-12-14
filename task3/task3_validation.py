import os
import pandas as pd
import yaml


# ------------------------------------------------
# 1. Set working directory
# ------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------
# 2. Load validation configuration
# ------------------------------------------------

config_file = os.path.join(
    BASE_DIR,
    "pipeline_config_validation.yaml"
)

with open(config_file, "r") as file:
    config = yaml.safe_load(file)

filters = config["filters"]

MIN_DEPTH = int(filters["min_depth"])
MIN_ALT_READS = int(filters["min_alt_reads"])

# YAML stores VAF as a proportion.
# Convert 0.05 into 5.0 percent.

MIN_VAF = float(filters["min_vaf"]) * 100

GERMLINE_FILTER = filters["germline_filter"]

print("\nVALIDATION CONFIGURATION LOADED")
print("Minimum depth:", MIN_DEPTH)
print("Minimum alternate reads:", MIN_ALT_READS)
print("Minimum VAF:", MIN_VAF, "%")


# ------------------------------------------------
# 3. Load input files
# ------------------------------------------------

certificate = pd.read_csv(
    os.path.join(BASE_DIR, "reference_standard_certificate.csv")
)

positive = pd.read_csv(
    os.path.join(BASE_DIR, "positive_control_unfiltered.tsv"),
    sep="\t"
)

negative = pd.read_csv(
    os.path.join(BASE_DIR, "negative_control_unfiltered.tsv"),
    sep="\t"
)

bed = pd.read_csv(
    os.path.join(BASE_DIR, "panel_targets.bed"),
    sep="\t",
    header=None,
    names=["chrom", "start", "end", "region"]
)


# ------------------------------------------------
# 4. Check required columns
# ------------------------------------------------

required_certificate = [
    "gene", "chrom", "pos_grch38", "ref", "alt",
    "protein_change", "certified_vaf_pct"
]

required_positive = [
    "gene", "chrom", "pos", "ref", "alt",
    "depth", "alt_reads", "vaf_pct", "filter"
]

required_negative = [
    "gene", "chrom", "pos", "ref", "alt",
    "depth", "alt_reads", "vaf_pct", "filter"
]

for column in required_certificate:
    if column not in certificate.columns:
        raise ValueError(f"Missing certificate column: {column}")

for column in required_positive:
    if column not in positive.columns:
        raise ValueError(f"Missing positive control column: {column}")

for column in required_negative:
    if column not in negative.columns:
        raise ValueError(f"Missing negative control column: {column}")


# Convert numeric columns

for df in [positive, negative]:
    for column in ["pos", "depth", "alt_reads", "vaf_pct"]:
        df[column] = pd.to_numeric(df[column], errors="raise")

certificate["pos_grch38"] = pd.to_numeric(
    certificate["pos_grch38"], errors="raise"
)

bed["start"] = pd.to_numeric(bed["start"], errors="raise")
bed["end"] = pd.to_numeric(bed["end"], errors="raise")


# Standardise chromosome values

certificate["chrom"] = certificate["chrom"].astype(str)
positive["chrom"] = positive["chrom"].astype(str)
negative["chrom"] = negative["chrom"].astype(str)
bed["chrom"] = bed["chrom"].astype(str)

print("\nINPUT FILES LOADED SUCCESSFULLY")


# ------------------------------------------------
# 5. Positive control validation
# ------------------------------------------------

positive_results = []

for _, cert in certificate.iterrows():

    gene = cert["gene"]
    chrom = str(cert["chrom"])
    position = int(cert["pos_grch38"])
    ref = cert["ref"]
    alt = cert["alt"]

    # Find matching certified variant

    match = positive[
        (positive["gene"] == gene) &
        (positive["chrom"] == chrom) &
        (positive["pos"] == position) &
        (positive["ref"] == ref) &
        (positive["alt"] == alt)
    ]

    # Check panel location
    # BED coordinates are zero-based and end-exclusive.

    target = bed[
        (bed["chrom"] == chrom) &
        (bed["start"] <= position - 1) &
        (bed["end"] > position - 1)
    ]

    if target.empty:
        panel_status = "OUTSIDE_PANEL"
    else:
        panel_status = "INSIDE_PANEL"

    observed_vaf = None

    if match.empty:

        decision = "NOT_DETECTED"

        evidence = "Certified mutation not found in positive control"

        if panel_status == "OUTSIDE_PANEL":
            evidence += "; Certified position is outside panel"

    else:

        variant = match.iloc[0]

        observed_vaf = float(variant["vaf_pct"])

        failed_checks = []

        if variant["depth"] < MIN_DEPTH:
            failed_checks.append("FAIL_DEPTH")

        if variant["alt_reads"] < MIN_ALT_READS:
            failed_checks.append("FAIL_ALT_READS")

        if observed_vaf < MIN_VAF:
            failed_checks.append("FAIL_VAF")

        if panel_status == "OUTSIDE_PANEL":
            decision = "OUTSIDE_PANEL"

        elif GERMLINE_FILTER and variant["filter"] == "germline_common":
            decision = "GERMLINE_FILTERED"

        elif failed_checks:
            decision = "FAIL_FILTERS"

        else:
            decision = "PASS_MEASURABLE_FILTERS"

        evidence = (
            f"Depth={variant['depth']}, "
            f"Alt reads={variant['alt_reads']}, "
            f"VAF={observed_vaf}%"
        )

        if failed_checks:
            evidence += "; Failed checks: " + ", ".join(failed_checks)

        if GERMLINE_FILTER and variant["filter"] == "germline_common":
            evidence += "; Germline common filter applied"

    positive_results.append({

        "gene": gene,
        "protein_change": cert["protein_change"],
        "position": position,
        "certified_vaf_pct": cert["certified_vaf_pct"],
        "observed_vaf_pct": observed_vaf,
        "panel_status": panel_status,
        "decision": decision,
        "evidence": evidence

    })


# Save positive control output

positive_results_df = pd.DataFrame(positive_results)

positive_results_df.to_csv(
    os.path.join(BASE_DIR, "positive_control_validation.csv"),
    index=False
)


# ------------------------------------------------
# 6. Negative control validation
# ------------------------------------------------

negative_results = []

for _, variant in negative.iterrows():

    failed_checks = []

    if variant["depth"] < MIN_DEPTH:
        failed_checks.append("FAIL_DEPTH")

    if variant["alt_reads"] < MIN_ALT_READS:
        failed_checks.append("FAIL_ALT_READS")

    if variant["vaf_pct"] < MIN_VAF:
        failed_checks.append("FAIL_VAF")

    if GERMLINE_FILTER and variant["filter"] == "germline_common":

        status = "GERMLINE_FILTERED"

    elif failed_checks:

        status = "FAIL_FILTERS"

    else:

        status = "UNEXPECTED_PASS"

    if failed_checks:
        evidence = ", ".join(failed_checks)
    else:
        evidence = "No depth, alternate-read or VAF failure"

    if GERMLINE_FILTER and variant["filter"] == "germline_common":
        evidence += "; Germline common filter applied"

    if status == "UNEXPECTED_PASS":
        evidence += "; Unexpected variant retained; investigation required"

    result = variant.to_dict()

    result["new_filter_status"] = status
    result["evidence"] = evidence

    negative_results.append(result)


# Save negative control output

negative_results_df = pd.DataFrame(negative_results)

negative_results_df.to_csv(
    os.path.join(BASE_DIR, "negative_control_validation.csv"),
    index=False
)


# ------------------------------------------------
# 7. Display positive control results
# ------------------------------------------------

print("\nPOSITIVE CONTROL VALIDATION")

print(
    positive_results_df[
        [
            "gene",
            "protein_change",
            "observed_vaf_pct",
            "panel_status",
            "decision"
        ]
    ].to_string(index=False)
)

print("\nPOSITIVE CONTROL SUMMARY")

print(positive_results_df["decision"].value_counts())


# ------------------------------------------------
# 8. Display negative control results
# ------------------------------------------------

print("\nNEGATIVE CONTROL VALIDATION")

print(
    negative_results_df[
        ["new_filter_status", "evidence"]
    ].to_string(index=False)
)

print("\nNEGATIVE CONTROL SUMMARY")

print(negative_results_df["new_filter_status"].value_counts())


# ------------------------------------------------
# 9. Output files
# ------------------------------------------------

print("\nOUTPUT FILES CREATED:")

print("1. positive_control_validation.csv")
print("2. negative_control_validation.csv")

print("\nVALIDATION COMPLETED")

TASK 2 – CLINICAL VARIANT REPORT CHECKER

1. OBJECTIVE

The aim of this task is to develop a Python script to check draft clinical variant reports and identify errors before final report approval.

2. INPUT FILES

- draft_reports.csv – Draft clinical reports.
- P01.vcf to P05.vcf – Patient variant files.
- variant_annotation.tsv – Variant annotation details.
- preferred_transcripts.tsv – Preferred gene transcripts.
- gene_symbols.tsv – Approved and old gene symbols.
- previous_errors.txt – Examples of previously reported errors.

3. SOFTWARE AND DEPENDENCIES

- Python 3.11.18
- pandas 3.1.2

pandas is used to read and analyse the input files.

4. HOW TO RUN

Keep all input files and the Python script in the same folder.

Run the following command:

python3 task2_report_checker.py

5. CHECKS PERFORMED

The script performs the following checks:

1. Variant presence
   - Checks whether the reported variant is present in the patient's VCF file.

2. Allele fraction
   - Calculates the allele fraction from the VCF read counts.
   - Compares it with the value in the draft report.

3. Zygosity
   - Checks whether the reported zygosity matches the VCF genotype.

4. Preferred transcript
   - Checks whether the correct preferred transcript is used.

5. cDNA and protein changes
   - Compares the reported changes with the supplied annotation file.

6. Genomic position
   - Checks whether the genomic position matches the reference data and genome build.

7. Gene symbol
   - Checks whether the reported gene symbol is approved.

6. PREVIOUS ERRORS ADDRESSED

The previous_errors.txt file describes two types of errors.

Transcript mismatch:
- The reported transcript may be incorrect.
- The cDNA and protein changes are checked against the supplied annotation data.

Incorrect allele fraction:
- The reported allele fraction may not match the VCF data.
- The script calculates the allele fraction using alternate read depth and total read depth.

Note: The script uses the supplied reference files to perform these checks. It does not directly read previous_errors.txt.

7. OUTPUT FILES

The script generates two CSV files.

checker_results.csv:
- Contains results for all 7 variant records.
- Includes decisions and supporting evidence.

problem_summary.csv:
- Contains only variants that need attention.
- Includes the reasons and supporting evidence.

8. FINAL RESULTS

A total of 7 variant records were checked.

PASS:
- Count: 3.
- These records passed the implemented checks.

WARNING:
- Count: 1.
- This record needs additional review.

BLOCK:
- Count: 3.
- These records contain issues that must be corrected before report approval.

Problems identified:

R1 – CDKN2A
- Problem: Transcript, cDNA or protein annotation mismatch.
- Action: Review the transcript and corresponding cDNA and protein changes.

R2 – TP53
- Problem: Reported allele fraction is 45%, while the calculated value is 38%.
- Action: Check the reported allele fraction against the VCF read counts.

R4 – MLH1
- Problem: The reported variant was not found at the reported position in the patient VCF. The annotation check also failed. The reported GRCh38 position was 37067240, while the expected GRCh38 position was 37025749.
- Action: Verify the genomic position, genome build and variant annotation before approving the report.

R5 – MLL2
- Problem: Old gene symbol.
- Approved gene symbol: KMT2D.
- Action: Update the gene symbol to KMT2D and review the report.

9. ASSUMPTIONS AND LIMITATIONS

- The supplied VCF files are assumed to belong to the correct patients.
- The supplied annotation and transcript files are used as reference data.
- Allele fraction is calculated using alternate read depth divided by total read depth.
- The annotation-matching check currently uses the GRCh38 position column.
- Genome position checking supports GRCh37 and GRCh38, but the annotation-matching check requires further improvement for complete support of both builds.
- Patient sex cannot be independently verified using the supplied files.
- Clinical pathogenicity is not evaluated.
- Final reports require review by a qualified scientist.

10. CONCLUSION

The Python script checked all 7 variant records and identified:

- 3 BLOCK cases.
- 1 WARNING case.
- 3 PASS cases.

The output CSV files provide the results and supporting evidence to help review and correct draft reports before final approval.

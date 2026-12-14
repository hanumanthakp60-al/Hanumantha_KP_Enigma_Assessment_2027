# TASK 3 – POSITIVE AND NEGATIVE CONTROL VALIDATION

## 1. OBJECTIVE

The aim of this task is to check whether the expected variants in the positive control are detected and whether unexpected variants are present in the negative control.

## 2. INPUT FILES

- `reference_standard_certificate_original.csv` – Backup of the original certified variant list.
- `reference_standard_certificate.csv` – Updated reference certificate with validation findings.
- `panel_targets.bed` – Contains the targeted genomic regions.
- `positive_control_unfiltered.tsv` – Positive control variant results.
- `negative_control_unfiltered.tsv` – Negative control variant results.
- `pipeline_config.yaml` – Original production pipeline settings.
- `pipeline_config_validation.yaml` – Proposed settings used for validation.

## 3. SOFTWARE AND DEPENDENCIES

- Python 3.11.18
- pandas 3.1.2
- PyYAML

Pandas is used to read and analyse the input files. PyYAML is used to read the validation configuration.

## 4. SCRIPTS

- `update_reference.py` – Compares the positive control results with the certified reference variants and updates the reference certificate with findings.
- `task3_validation.py` – Performs positive and negative control validation using the proposed settings in `pipeline_config_validation.yaml`.

## 5. ANALYSIS PERFORMED

The following checks were performed:

1. Positive control validation
   - Compared detected variants with the certified reference variants.
   - Checked whether expected variants were detected.

2. Panel region check
   - Checked whether the variants were inside the supplied panel regions.

3. Read depth check
   - Evaluated a minimum depth of 100 reads.

4. Alternate read check
   - Evaluated a minimum of 8 alternate reads.

5. VAF check
   - Evaluated a proposed VAF threshold of 5%.

6. Negative control validation
   - Checked negative control variants using the evaluated filters.
   - Checked for unexpected variants passing the filters.

7. Strand bias review
   - Reviewed whether the available data were sufficient to evaluate strand bias.

## 6. POSITIVE CONTROL RESULTS

- Total certified variants: 10.
- Variants meeting the evaluated filters: 9.
- One variant was outside the supplied panel region.

KIT p.D816V:

- The variant was not detected.
- Its certified position was outside the supplied panel target.
- The panel coverage and certified position should be reviewed.

Low-VAF variants:

- Three variants had VAF values below the original 10% threshold.
- These variants met the proposed 5% threshold and the other evaluated filters.

## 7. NEGATIVE CONTROL RESULTS

- Total variants reviewed: 24.
- 22 variants failed one or more evaluated filters.
- 2 variants were marked as germline filtered.
- No variants unexpectedly passed the evaluated filters.

This indicates that no negative control variants passed the evaluated filters.

## 8. STRAND BIAS REVIEW

- Strand bias could not be confirmed.
- Forward and reverse alternate-read counts were not provided.
- Additional strand-level evidence is required for proper evaluation.

The strand bias status is therefore recorded as `NOT_VERIFIED`.

## 9. PIPELINE CONFIGURATION

- Original minimum VAF threshold: 10%.
- Proposed VAF threshold evaluated: 5%.

The 5% threshold was evaluated to check whether low-VAF variants could be detected.

Important points:

- The proposed threshold is not approved for production use.
- Further validation is required before changing the production pipeline.
- The original production configuration was kept unchanged.
- The validation script reads the separate `pipeline_config_validation.yaml` file.

## 10. OUTPUT FILES

- `positive_control_validation.csv` – Contains positive control validation results.
- `negative_control_validation.csv` – Contains negative control validation results.
- `final_decision_summary.csv` – Contains final variant-level evidence and decisions. This is a separately prepared summary file.

## 11. HOW TO RUN

Open the Task 3 folder:

```bash
cd ~/Downloads/Enigma_Assessment/task3
```

Run the reference update script:

```bash
python3 update_reference.py
```

Run the validation script:

```bash
python3 task3_validation.py
```

The validation script creates the positive and negative control validation output files.

## 12. FINAL CONCLUSION

The positive control showed that 9 out of 10 certified variants met the evaluated filters.

The KIT p.D816V variant requires investigation because its certified position is outside the supplied panel region.

For the negative control, no variants passed the evaluated filters. A total of 22 variants failed one or more filters, while 2 were marked as germline filtered.

Further validation is required for strand bias and the proposed 5% VAF threshold before making changes to the production pipeline.

This analysis was performed using the supplied assessment data. It is not a complete clinical validation or a production pipeline rerun.

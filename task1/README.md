Task 1: Exome QC Assessment

1. Objective

The objective of this task is to evaluate the quality of 12 exome sequencing samples using the supplied QC data and guidelines.

Based on the QC results, each sample is assigned one of the following decisions:

- Release
- Release with a note
- Sequence more
- Re-prepare
- Hold

2. Software and Dependencies

The analysis was performed using Python and pandas.

Software versions:

- Python: 3.11.18
- pandas: 3.1.2

Dependency:

- pandas – Used for reading, inspecting and analysing the QC CSV file.

No additional Python libraries are required.

3. Files Included

- task1_qc_analysis.py – Python script for QC data inspection and flag generation.
- qc_table.csv – Input file containing QC metrics for 12 samples.
- qc_guidelines.csv – Supplied QC guidelines.
- QC_Decision_Summary.csv – Final QC decisions for all samples.

4. How to Run the Script

Keep the Python script and `qc_table.csv` in the same folder.

Install pandas if it is not already installed:

python3 -m pip install pandas


Run the script:

python3 task1_qc_analysis.py


The script performs the following operations:

1. Reads the QC data.
2. Checks the dataset structure.
3. Identifies missing values and duplicate sample IDs.
4. Checks coverage, target bases, duplication, contamination and sex mismatch.
5. Displays informational QC metrics.

5. QC Guidelines Considered

The following criteria were considered based on the supplied guideline sheet.

Mean coverage
- Required: At least 100x.

Target bases at 20x
- Required: At least 95%.

Duplication rate
- Pass: 20% or below.
- Note: Above 20% to 30%.
- High duplication: Above 30%.

Contamination
- Required: Below 2%.

Reported and inferred sex
- Both should match.

Median insert size
- Expected range: 180–350 bp.

Other metrics were also reviewed:

- Estimated library size.
- Het/hom ratio.
- Low-VAF percentage.

These were treated as supporting information and not independent pass/fail criteria.

6. Dataset Inspection

The dataset contained:

- Total samples: 12.
- Total columns: 14.
- Missing values: 0.
- Duplicate sample IDs: 0.

All samples had complete QC information.

7. Final QC Decisions

S01 – Release
- Coverage and target bases passed.
- Duplication and contamination checks passed.
- Sex information matched.

S02 – Release
- QC checks passed.
- Sex information matched.

S03 – Re-prepare
- Coverage: 96.4x.
- Target bases: 93.4%.
- Duplication: 46.8%.
- Insert size: 138 bp.
- Multiple library quality issues were observed.

S04 – Release
- QC checks passed.
- Sex information matched.

S05 – Hold
- Reported sex: F.
- Inferred sex: M.
- Sex information did not match.

S06 – Hold
- Reported sex: M.
- Inferred sex: F.
- Sex information did not match.

S07 – Release
- Main QC checks passed.
- Higher het/hom ratio and low-VAF percentage were reviewed as informational metrics.

S08 – Release
- Main QC checks passed.

S09 – Release
- Main QC checks passed.
- Het/hom ratio was reviewed as informational.

S10 – Release
- Main QC checks passed.

S11 – Sequence more
- Coverage: 86.2x.
- Target bases: 91.8%.
- Other library QC indicators were acceptable.

S12 – Release with a note
- Duplication rate: 23.6%.
- This falls within the note range.
- Other main QC checks passed.

8. Where Guideline-Only Decisions Could Be Misleading

The guideline thresholds are useful for identifying QC issues, but individual metrics should also be considered together before making a final decision.

S03 – Re-prepare instead of simply sequencing more

- Coverage is below the required level.
- Duplication is very high at 46.8%.
- Insert size is short at 138 bp.
- Estimated library size is 21 million.

These combined observations suggest possible library quality problems.

Therefore, re-preparing the library is recommended instead of simply adding more sequencing.

S07 – Release despite unusual informational metrics

- Het/hom ratio: 2.71.
- Low-VAF calls: 9.4%.

These values were reviewed but were not assigned independent failure thresholds in the supplied guidelines. The main QC checks passed, so the sample was released.

S09 – Release despite a higher het/hom ratio

- Het/hom ratio: 2.38.

Since this is an informational metric without a defined failure threshold in the supplied guidelines, it was not used alone to reject the sample.

9. Note to the Lab

The QC assessment identified two samples (S05 and S06) with reported and inferred sex mismatches. These samples should be held for further investigation before release.

S03 is recommended for library re-preparation due to multiple library quality concerns, including high duplication and short insert size.

S11 requires additional sequencing because its coverage and target bases at 20x are below the required levels, while its other library QC indicators are acceptable.

S12 can be released with a note regarding its duplication rate.

The remaining samples meet the main QC requirements and can be released.

10. Assumptions and Limitations

- The supplied QC data and guideline sheet were treated as the source of truth.
- No external datasets or additional sample information were used.
- Informational metrics were not treated as independent failure criteria.
- The S03 re-preparation decision is based on combined QC evidence and is a recommendation rather than an explicitly defined guideline rule.
- The assessment uses the supplied synthetic dataset.

11. Conclusion

All 12 samples were reviewed using the supplied QC metrics and guidelines.

The final decisions are:

- Release: 7 samples.
- Release with a note: 1 sample.
- Sequence more: 1 sample.
- Re-prepare: 1 sample.
- Hold: 2 samples.

The QC assessment was performed using a Python script, and the final release decisions were made by considering the QC results together with the supplied guidelines.

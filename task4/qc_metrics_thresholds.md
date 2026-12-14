Task 4 – QC Metrics and Thresholds

1. Introduction

QC is performed to check whether sequencing data are good enough for analysis.

The following checks and thresholds are proposed for this pipeline. These values are examples and must be validated before clinical use.

2. Sample QC

 Read Quality
- Proposed threshold: At least 80% of bases should have a Q30 score or above.
- Why it is checked: To check the accuracy of sequencing bases.
- Action if failed: Review the data or repeat sequencing.

 Mapping Rate
- Proposed threshold: At least 90%.
- Why it is checked: To check whether reads match the reference genome.
- Action if failed: Check read quality, contamination and reference genome settings.

 On-target Rate
- Proposed threshold: At least 80%.
- Why it is checked: To check whether reads cover the required panel regions.
- Action if failed: Review library preparation and panel performance.

 UMI Family Size
- Proposed threshold: At least 3 reads per strand family.
- Why it is checked: To create reliable consensus reads.
- Action if failed: Flag families with low read support.

 Duplex Support
- Proposed threshold: Both DNA strands should support a duplex consensus variant.
- Why it is checked: To help reduce sequencing errors.
- Action if failed: Flag variants without duplex support for review.

 Molecular Depth
- Proposed target: Around 500 independent duplex molecules at important positions.
- Why it is checked: To check whether enough original DNA molecules are available.
- Action if failed: Flag regions with low molecular depth.

 Contamination
- Expected result: No significant contamination or unexpected sample mixture.
- Why it is checked: To check sample quality and identity.
- Action if failed: Investigate possible contamination before releasing results.

3. Run QC

 Negative Control
- Expected result: No unexpected reportable variants.
- Action if failed: Investigate possible contamination or assay background.

 Positive Control
- Expected result: Expected variants should be detected.
- Action if failed: Check assay performance and review the pipeline.

 Sequencing Quality
- Expected result: The sequencing run should meet platform requirements.
- Action if failed: Review the sequencing run.

 Sample IDs
- Expected result: Sample IDs should match the sample sheet.
- Action if failed: Stop the analysis and check sample identity.

4. FFPE Sample Checks

FFPE DNA may be damaged during tissue storage and processing.

- Check DNA quality and fragmentation.
- Look for possible C>T and G>A errors caused by DNA damage.
- Check duplex support for detected variants.
- Flag suspicious variants for review.

5. cfDNA Sample Checks

cfDNA is obtained from blood plasma and may contain very little tumour DNA.

- Check the amount of usable DNA.
- Check independent molecule depth.
- Check duplex support.
- Flag samples with insufficient molecular depth.

6. Difference Between FFPE and cfDNA QC

 FFPE Samples
- Check DNA damage and fragmentation.
- Look for possible C>T and G>A errors.
- Check the number of usable DNA molecules.
- Duplex support helps reduce DNA damage-related errors.
- Low DNA quality may affect consensus generation.

 cfDNA Samples
- Check DNA quantity and library quality.
- Check for low-level background errors.
- Give extra importance to independent molecule depth.
- Duplex support helps detect low-frequency variants.
- Low tumour DNA amount is a common concern.

Both sample types should pass the general QC checks before variant interpretation.

7. Final Note

The thresholds in this document are proposed values for the assessment.

They must be tested and confirmed before using the pipeline in a clinical laboratory.

High read depth alone is not enough. The number of independent DNA molecules is also important.

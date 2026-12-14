Enigma Genomics – Bioinformatics Internship Assessment 2027

1. Introduction

This repository contains my work for the Enigma Genomics Bioinformatics Internship Assessment 2027.

The assessment includes four tasks related to sample quality control, variant report checking, control validation and pipeline design.

Each task is organized into a separate folder containing the required input files, scripts, results and documentation.

2. Folder Structure


Enigma_Assessment/
│
├── README.md
│
├── task1/
│   ├── qc_table.csv
│   ├── qc_guidelines.csv
│   ├── task1_qc_analysis.py
│   ├── QC_Decision_Summary.csv
│   └── README.md
│
├── task2/
│   ├── draft_reports.csv
│   ├── variant_annotation.tsv
│   ├── gene_symbols.tsv
│   ├── preferred_transcripts.tsv
│   ├── previous_errors.txt
│   ├── P01.vcf
│   ├── P02.vcf
│   ├── P03.vcf
│   ├── P04.vcf
│   ├── P05.vcf
│   ├── task2_report_checker.py
│   ├── checker_results.csv
│   ├── problem_summary.csv
│   └── README.md
│
├── task3/
│   ├── reference_standard_certificate_original.csv
│   ├── positive_control_unfiltered.tsv
│   ├── negative_control_unfiltered.tsv
│   ├── panel_targets.bed
│   ├── pipeline_config.yaml
│   ├── pipeline_config_validation.yaml
│   ├── update_reference.py
│   ├── task3_validation.py
│   ├── reference_standard_certificate.csv
│   ├── positive_control_validation.csv
│   ├── negative_control_validation.csv
│   ├── final_decision_summary.csv
│   └── README.md
│
└── task4/
    ├── README.md
    ├── pipeline_design.md
    ├── pipeline_workflow.md
    └── qc_metrics_thresholds.md


3. Task Overview

Task 1 – Sample Quality Control

Objective: To evaluate sequencing sample quality using different QC metrics.

Work performed:
- Inspected sample QC data.
- Checked coverage, target coverage, duplication, contamination and sex consistency.
- Applied proposed QC criteria.
- Prepared sample-wise QC decisions.
- Created a Python script for QC analysis.

Main output:
- QC_Decision_Summary.csv

Task 2 – Variant Report Checking

Objective: To check whether reported variants match the available source data.

Work performed:
- Checked gene symbols against approved gene names.
- Checked variant positions and annotations.
- Compared reported allele fractions with calculated values.
- Checked variant presence in patient VCF files.
- Identified report errors and warnings.
- Prepared a Python script for automated checking.

Main outputs:
- checker_results.csv
- problem_summary.csv

Task 3 – Positive and Negative Control Validation

Objective: To check whether expected variants are detected in positive controls and unexpected variants are identified in negative controls.

Work performed:
- Compared positive control results with the reference certificate.
- Checked variant positions, depth and allele fractions.
- Evaluated negative control variants using proposed filters.
- Updated the reference certificate while preserving the original file.
- Prepared Python scripts for validation.

Main outputs:
- positive_control_validation.csv
- negative_control_validation.csv
- reference_standard_certificate.csv
- final_decision_summary.csv

Task 4 – UMI-Based Somatic Variant Calling Pipeline Design

Objective: To design a proposed UMI-based pipeline for somatic variant detection.

Work performed:
- Selected suitable bioinformatics tools.
- Explained the pipeline steps.
- Prepared a workflow diagram.
- Proposed QC metrics and thresholds.
- Described considerations for FFPE and cfDNA samples.

Main files:
- pipeline_design.md
- pipeline_workflow.md
- qc_metrics_thresholds.md

Note: Task 4 is a pipeline design exercise. No actual sequencing data were processed.

4. Software and Tools

The assessment uses or proposes the following tools:

- Python
- Pandas
- Linux
- VCF format
- FastQC
- MultiQC
- Picard
- fgbio
- BWA-MEM2
- Samtools
- GATK Mutect2
- GATK FilterMutectCalls
- Ensembl VEP

5. Important Notes

- Original input files have been retained.
- Python scripts and output files are included in their respective task folders.
- Proposed QC thresholds require further validation before clinical use.
- Some validation checks have limitations because of the available input data.
- Task 4 describes a proposed workflow and has not been executed.

6. Conclusion

This assessment helped me understand practical bioinformatics workflows involving sequencing QC, variant report validation, control validation and UMI-based pipeline design.

The scripts, results and documentation for each task are provided in the respective folders.

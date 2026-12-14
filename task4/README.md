Task 4 – UMI-Based Somatic Variant Calling Pipeline

1. Introduction

This task describes a proposed pipeline for identifying possible tumour-related genetic variants from sequencing data.

The pipeline uses UMIs (Unique Molecular Identifiers) to reduce sequencing errors and improve confidence in variant detection.

The samples may come from FFPE tumour tissue or cfDNA from blood plasma.

2. Tools Used

- FastQC – Checks sequencing read quality.
- MultiQC – Combines QC reports.
- Picard – Converts FASTQ files into unmapped BAM format.
- fgbio – Extracts UMIs, groups reads and generates consensus reads.
- BWA-MEM2 – Aligns reads to the reference genome.
- Samtools – Handles and processes BAM files.
- GATK Mutect2 – Identifies possible somatic variants.
- GATK FilterMutectCalls – Filters called variants.
- Ensembl VEP – Adds gene and variant information.

3. Files Included

- README.md – Provides an overview of the task.
- pipeline_design.md – Explains the pipeline steps and tools.
- pipeline_workflow.md – Shows the pipeline workflow as a diagram.
- qc_metrics_thresholds.md – Explains QC checks and proposed thresholds.

4. Main Workflow

Step 1: FASTQ quality checking
- Check sequencing read quality using FastQC.
- Combine reports using MultiQC.

Step 2: FASTQ to BAM conversion
- Convert FASTQ files into unmapped BAM format using Picard.

Step 3: UMI extraction
- Extract UMI information from both R1 and R2 reads using fgbio.

Step 4: Read alignment
- Align reads to the GRCh38 reference genome using BWA-MEM2.

Step 5: UMI grouping
- Group reads using their UMI information and alignment positions.

Step 6: Single-strand consensus generation
- Generate consensus reads from reads belonging to the same original DNA strand.

Step 7: Duplex consensus generation
- Combine information from complementary DNA strands.
- Generate duplex consensus reads to reduce sequencing errors.

Step 8: Consensus read realignment
- Align the consensus reads to the reference genome before variant calling.

Step 9: Variant calling and filtering
- Use GATK Mutect2 to identify possible somatic variants.
- Use GATK FilterMutectCalls to filter the called variants.

Step 10: Variant annotation and final output
- Use Ensembl VEP to add gene and variant information.
- Prepare the filtered variant list with supporting evidence and QC information for scientist review.

5. Important Points

- Both R1 and R2 contain UMI information.
- The read structure is 5M2S+T.
- GRCh38 is used as the reference genome.
- Matched normal samples are not available.
- Tumour-only analysis is proposed.
- FFPE and cfDNA samples require different QC considerations.
- Duplex consensus helps reduce sequencing errors.

6. Limitations

- Some inherited variants may remain because matched normal samples are unavailable.
- Low tumour DNA levels may affect variant detection.
- DNA damage in FFPE samples may introduce false-positive variants.
- The proposed QC thresholds require validation before clinical use.
- Final variant results require scientist review.

7. Conclusion

This task presents a proposed UMI-based pipeline for somatic variant detection.

The pipeline includes read quality checking, UMI extraction, alignment, consensus generation, variant calling, filtering and annotation.

The final variant results will include supporting evidence and QC information for scientist review.

This is a pipeline design exercise. No actual sequencing data were processed for Task 4.

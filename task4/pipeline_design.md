Task 4 – UMI-Based Somatic Variant Calling Pipeline Design

1. Introduction

The aim of this pipeline is to identify possible tumour-related genetic variants from sequencing data.

The pipeline uses Unique Molecular Identifiers (UMIs) to identify DNA molecules and reduce sequencing errors.

It is designed for samples obtained from:

- FFPE tumour tissue.
- Cell-free DNA (cfDNA) from blood plasma.

The proposed workflow includes quality checking, UMI extraction, read alignment, consensus generation, variant calling and annotation.

2. Input Data

The main input files are:

- Paired-end FASTQ files (R1 and R2).
- GRCh38 reference genome.
- Reference genome index files.
- Target panel BED file.
- Known variant databases and other supporting resources, where available.

The read structure is assumed to be 5M2S+T.

This means:
- First 5 bases contain the UMI.
- Next 2 bases are skipped.
- Remaining bases contain the sequencing read.

Both R1 and R2 contain UMI information.

3. Tools Used

FastQC: Checks the quality of raw sequencing reads.

MultiQC: Combines quality reports from multiple samples.

Picard: Converts FASTQ files into unmapped BAM files.

fgbio: Extracts UMIs, groups reads from the same original DNA molecule and generates consensus reads.

BWA-MEM2: Aligns sequencing reads to the GRCh38 reference genome.

Samtools: Sorts, indexes and processes BAM files.

GATK Mutect2: Identifies possible somatic variants.

GATK FilterMutectCalls: Filters low-confidence variant calls.

Ensembl VEP: Adds gene names, variant effects and other annotation information.

4. Proposed Pipeline Workflow

Step 1: FASTQ Quality Checking

Tools: FastQC and MultiQC

- Check the quality of raw sequencing reads.
- Check read length, base quality, adapter content and duplication.
- Combine reports using MultiQC.

Purpose: To identify poor-quality sequencing data before further analysis.

Step 2: FASTQ to Unmapped BAM Conversion

Tool: Picard

- Convert paired-end FASTQ files into unmapped BAM format.
- Preserve read information for further processing.

Purpose: To prepare sequencing data for UMI extraction.

Step 3: UMI Extraction

Tool: fgbio

- Extract UMI information from both R1 and R2.
- Store UMI information in the read records.
- Follow the assumed 5M2S+T read structure.

Purpose: To identify reads originating from the same original DNA molecule.

Step 4: Read Alignment

Tool: BWA-MEM2

- Align the reads to the GRCh38 reference genome.
- Generate aligned BAM files.
- Sort and index the alignment files using Samtools.

Purpose: To identify the genomic location of each read.

Step 5: UMI Grouping

Tool: fgbio

- Group reads using UMI information and alignment positions.
- Identify reads that may have originated from the same DNA molecule.

Purpose: To prepare reads for consensus generation.

Step 6: Single-Strand Consensus Generation

Tool: fgbio

- Combine reads belonging to the same original DNA strand.
- Generate single-strand consensus reads.

Purpose: To reduce errors introduced during sequencing.

Step 7: Duplex Consensus Generation

Tool: fgbio

- Combine information from complementary DNA strands.
- Generate duplex consensus reads when evidence from both strands is available.

Purpose: To improve confidence in variant detection and reduce sequencing errors.

Step 8: Consensus Read Processing and Alignment

Tools: fgbio and BWA-MEM2

- Apply consensus read quality filtering.
- Align the consensus reads to the GRCh38 reference genome.
- Prepare the resulting files for variant calling.

Purpose: To ensure that high-quality consensus reads are used for downstream analysis.

Step 9: Variant Calling

Tool: GATK Mutect2

- Identify possible tumour-related genetic variants.
- Perform tumour-only variant calling because matched normal samples are unavailable.
- Use supporting resources such as a panel of normals and germline resource, if available.

Purpose: To identify possible somatic variants.

Step 10: Variant Filtering

Tool: GATK FilterMutectCalls

- Filter low-confidence variant calls.
- Review variant quality and supporting evidence.

Purpose: To reduce false-positive variant calls.

Step 11: Variant Annotation

Tool: Ensembl VEP

- Add gene names and variant consequences.
- Identify possible effects of variants.
- Add relevant annotation information.

Purpose: To make variant results easier to interpret.

Step 12: Final Output

Prepare a final variant list containing:

- Chromosome and genomic position.
- Reference and alternate alleles.
- Gene name.
- Variant annotation.
- Variant allele frequency (VAF).
- Read depth and supporting evidence.
- QC and filtering information.

The final results should be reviewed by a qualified scientist.

5. Important Pipeline Considerations

 UMI Information

Both R1 and R2 contain UMI information. Correct extraction and grouping are important for reliable consensus generation.

 FFPE Samples

FFPE samples may contain DNA damage and fragmentation. These issues can introduce false-positive variant calls.

 cfDNA Samples

cfDNA samples may contain low levels of tumour DNA. Sufficient independent molecule support is important for detecting low-frequency variants.

 Tumour-Only Analysis

Matched normal samples are not available. Therefore, some inherited variants may remain in the final results.

A panel of normals and germline reference resources may help, but they cannot completely replace a matched normal sample.

6. Assumptions

The proposed pipeline uses the following assumptions:

- Paired-end sequencing data are available.
- Both reads contain UMI information.
- The UMI read structure is 5M2S+T.
- GRCh38 is the reference genome.
- Matched normal samples are unavailable.
- Tumour-only variant calling will be performed.
- Samples may include FFPE tissue or cfDNA.

7. Limitations

- No matched normal samples are available to distinguish all inherited variants from somatic variants.
- Low tumour DNA levels may affect variant detection.
- FFPE-related DNA damage may introduce false-positive calls.
- Low sequencing depth or insufficient independent molecules may reduce sensitivity.
- Proposed QC thresholds require validation before clinical use.
- Final variant interpretation requires scientist review.

8. Conclusion

This design describes a proposed UMI-based somatic variant calling pipeline.

The workflow uses quality checking, UMI extraction, alignment, consensus generation, variant calling, filtering and annotation.

UMI-based consensus generation can improve confidence in variant detection by reducing sequencing errors.

This is a pipeline design exercise. No actual sequencing data were processed for Task 4.

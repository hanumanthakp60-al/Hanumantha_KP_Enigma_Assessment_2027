Task 4 – Pipeline Workflow

 Workflow Diagram:

Paired-end FASTQ files 
↓ 
Quality Check (FastQC / MultiQC) 
↓
FASTQ to Unmapped BAM (Picard) 
↓ 
UMI Extraction from R1 and R2 (fgbio) 
↓ 
Read Alignment (BWA-MEM2) 
↓ 
BAM Sorting and Indexing (Samtools) 
↓ 
UMI Grouping (fgbio) 
↓ 
Single-Strand Consensus Generation (fgbio) 
↓ 
Duplex Consensus Generation (fgbio) 
↓ 
Consensus Read Realignment (BWA-MEM2) 
↓ 
Variant Calling (GATK Mutect2) 
↓ 
Variant Filtering (GATK FilterMutectCalls) 
↓ 
Variant Annotation (Ensembl VEP) 
↓ 
Final Variant List (Scientist Review)


Note:

This is a proposed workflow for the assessment. The tools and settings should be tested and validated before clinical use.

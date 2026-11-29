# TP53 Database Search and Sequence Annotation

## Project Overview
This project uses the NCBI BLASTN tool to identify and compare nucleotide sequences related to the human TP53 gene.

## Objective
To search a public nucleotide database, identify similar sequences, and interpret the results based on sequence identity, query coverage, and E-value.

## Tools and Database
- Database: NCBI Core Nucleotide (core_nt)
- Tool: NCBI BLASTN
- Query accession: NM_000546.6
- Query length: 2512 bp

## Methodology
1. Selected the human TP53 transcript sequence (NM_000546.6).
2. Submitted the nucleotide sequence to NCBI BLASTN.
3. Searched against the Core Nucleotide database.
4. Examined the resulting sequence matches.
5. Compared query coverage, percentage identity, and E-values.
6. Prepared an annotation table containing selected matching sequences and their interpretations.

## Results
The search identified highly similar human TP53 transcript records and a closely related chimpanzee TP53 transcript.

The results indicate strong sequence similarity and conservation among the selected records.

 ## Files
TP53_EMBOSS_Needle_Alignment.txt.out: Original EMBOSS Needle pairwise alignment output comparing human and chimpanzee TP53 sequences.
- TP53_annotation.md: Search parameters, annotation table, and interpretation.
- TP53_BLAST_Results (1).txt: Original BLAST search output.
- TP53_comparative_analysis.md: Comparative analysis of TP53 sequences.

## Conclusion
The database search identified closely related TP53 sequences and demonstrated high sequence similarity among the selected records.

## Reference
NCBI BLAST: https://blast.ncbi.nlm.nih.gov/Blast.cgi

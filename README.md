
# Scripted Bioinformatics Analysis Pipeline

## Overview
This project automates the analysis of multiple DNA sequences in FASTA format using Python.

It processes three FASTA files, performs sequence analysis, generates individual reports, and combines the results into one summary report.

## Pipeline Steps
1. Reads the input FASTA files.
2. Runs the sequence analyzer on each file.
3. Calculates sequence length, GC content, and nucleotide composition.
4. Generates individual CSV reports.
5. Combines all individual reports into one combined CSV report.
6. Stores all reports in the results folder.

## Input Files
- ecoli.fasta
- human_TP53.fasta
- chimpanzee_TP53.fasta

## Output
The results folder contains:
- ecoli_report.csv
- human_TP53_report.csv
- chimpanzee_TP53_report.csv
- combined_report.csv

## Requirements
- Python 3
- No external libraries required.

## How to Run
Open the project folder in Command Prompt and execute:

```bash
py pipeline.py
```

## Project Files
- `pipeline.py` - Runs the complete analysis pipeline.
- `sequence_analyzer.py` - Performs DNA sequence analysis.
- `ecoli.fasta` - E. coli DNA sequence data.
- `human_TP53.fasta` - Human TP53 sequence data.
- `chimpanzee_TP53.fasta` - Chimpanzee TP53 sequence data.
- `results/` - Stores individual and combined CSV reports.

## Reproducibility
The pipeline can be executed again using the same input files and Python environment to regenerate the analysis reports.

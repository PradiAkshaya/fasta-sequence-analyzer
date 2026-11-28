# 🧬 FASTA Sequence Analyzer

A Python-based bioinformatics project designed to analyze DNA sequences stored in FASTA format.

## 📌 Project Description

The FASTA Sequence Analyzer is a beginner-friendly bioinformatics tool that reads DNA sequences from FASTA files and calculates important sequence statistics.

It generates a CSV report containing the analysis results.

## ✨ Features

- Reads DNA sequences in FASTA format.
- Calculates sequence length.
- Calculates GC content (%).
- Determines nucleotide composition (A, T, G, C).
- Counts unknown and other characters.
- Exports analysis results into a CSV file.

## 🛠️ Technologies Used

- Python 3
- FASTA file format
- CSV

## 📂 Project Structure

```text
FASTA-Sequence-Analyzer/
│
├── sequence_analyzer.py
├── ecoli.fasta
├── test.fasta
└── sequence_report.csv
```

## 🚀 How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open Command Prompt in the project folder.
4. Run the following command:

```bash
python sequence_analyzer.py ecoli.fasta
```

To analyze the test file:

```bash
python sequence_analyzer.py test.fasta
```

## 📊 Sample Analysis

Example output for the E. coli sequence:

| Parameter | Result |
|---|---:|
| Sequence Length | 4,641,652 |
| GC Content | 50.79% |
| Adenine (A) | 1,142,742 |
| Thymine (T) | 1,141,382 |
| Guanine (G) | 1,177,437 |
| Cytosine (C) | 1,180,091 |

## 📁 Output

The program generates:

`sequence_report.csv`

This file stores the sequence analysis results.

## 🎯 Project Objective

To understand the fundamentals of bioinformatics and Python programming through DNA sequence analysis.

## 👩‍💻 Author

**Pradi Akshaya RA**

Bioinformatics Student(SRIHER)

---

*First Bioinformatics Project | 2026*

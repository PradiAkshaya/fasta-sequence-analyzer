# TP53 BLASTN Sequence Annotation

## 1. Search Parameters

| Parameter | Value |
|---|---|
| Database | NCBI Core Nucleotide (core_nt) |
| Program | BLASTN |
| Query accession | NM_000546.6 |
| Query length | 2512 bp |
| BLAST RID | GRMAUSKM014 |

## 2. Annotation Table

| Accession | Organism | Sequence Record | Query Cover | Identity | E-value | Interpretation |
|---|---|---|---|---|---|---|
| NM_000546.6 | Human | TP53 transcript variant 1 mRNA | 100% | 100.00% | 0.0 | Query self-match; not independent evidence. |
| HG975427.1 | Human | Processed TP53 transcript | 100% | 100.00% | 0.0 | Exact match across the query length. |
| NM_001276761.3 | Human | TP53 transcript variant 2 mRNA | 100% | 99.88% | 0.0 | Near-identical TP53 transcript. |
| AF307851.1 | Human | TP53 mRNA, complete CDS | 100% | 99.88% | 0.0 | Strong sequence similarity. |
| BC003596.1 | Human | TP53 cDNA clone, complete CDS | 99% | 99.88% | 0.0 | Very high similarity with slightly lower coverage. |
| XM_001172077.6 | Chimpanzee | Predicted TP53 transcript variant X2 | 100% | 99.36% | 0.0 | Strong cross-species sequence similarity. |

## 3. Overall Interpretation

The BLASTN search identified highly similar TP53 sequences, primarily from humans, along with a closely related chimpanzee sequence.

Human TP53 transcript records showed up to 100% identity, while the chimpanzee TP53 transcript showed 99.36% identity with 100% query coverage.

These findings indicate strong sequence conservation between the selected records. The query's own 100% match is a self-match and should not be considered independent confirmation .

## 4. Conclusion

The database search successfully identified closely related TP53 nucleotide sequences. The results support high sequence similarity between human TP53 transcript records and conservation of TP53 across the selected primate species.

## 5. Tool Used

NCBI BLASTN: https://blast.ncbi.nlm.nih.gov/Blast.cgi

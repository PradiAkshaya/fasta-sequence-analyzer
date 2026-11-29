# Human vs Chimpanzee TP53 Sequence Analysis

## Step 1: Sequence Alignment
Human TP53 and Chimpanzee TP53 mRNA sequences were compared using EMBOSS Needle for global pairwise sequence alignment.

**Alignment results:**
- Identity: 2499/2537 (98.5%)
- Similarity: 2499/2537 (98.5%)
- Gaps: 25/2537 (1.0%)

## Step 2: Nucleotide Substitutions

A total of 13 nucleotide substitutions were identified in the alignment.

| Human position | Human | Chimpanzee | Chimp position |
|---:|:---:|:---:|---:|
| 250 | G | A | 272 |
| 598 | G | A | 620 |
| 601 | C | T | 623 |
| 1473 | C | G | 1495 |
| 1506 | T | G | 1528 |
| 1601 | T | G | 1623 |
| 1881 | G | A | 1903 |
| 1976 | G | A | 1998 |
| 2009 | T | A | 2031 |
| 2188 | G | A | 2213 |
| 2323 | C | T | 2348 |
| 2364 | T | G | 2389 |
| 2436 | C | T | 2461 |

## Step 3: Coding Region Identification

**Human TP53 CDS:** 143–1324

**Chimpanzee TP53 CDS:** 165–1346

## Step 4: Preliminary Classification

- Coding substitutions: 3
- Outside CDS: 10

 
## Step 5: TP53 Protein Sequence Comparison

The predicted TP53 protein sequences of Homo sapiens and Pan troglodytes were compared.

**Human protein accession:** NP_000537.3

**Chimpanzee protein accession:** XP_001172077.2

### Results
- Both protein sequences were found to be identical.
- Protein sequence identity: 100%.
- No amino-acid differences were observed.

## Step 6: Codon-Level Analysis

Three nucleotide substitutions were identified within the annotated TP53 coding regions.

| Human position | Chimp position | CDS-relative position |
|---:|---:|---:|
| 250 | 272 | 108 |
| 598 | 620 | 456 |
| 601 | 623 | 459 |

All three substitutions correspond to the third nucleotide of their respective codons.

### Interpretation
Codon-level analysis confirmed that all three nucleotide substitutions are synonymous. Each substitution preserves the encoded amino acid, proline, and therefore does not alter the predicted TP53 protein sequence.

 
## Step 7: Summary of Findings

The comparison of human and chimpanzee TP53 sequences revealed:

1. 98.5% nucleotide sequence identity in the EMBOSS Needle global alignment.
2. 13 identified nucleotide substitutions.
3. Three substitutions within the annotated coding regions.
4. Ten substitutions outside the annotated coding regions.
5. Identical predicted TP53 protein sequences in the two records.

 

## Step 8: Verified Codon Analysis

The three coding-region nucleotide substitutions were examined at the codon level.

| Human position | Chimp position | Human codon | Chimp codon | Amino acid |
|---:|---:|:---:|:---:|---|
| 250 | 272 | CCG | CCA | Proline → Proline |
| 598 | 620 | CCG | CCA | Proline → Proline |
| 601 | 623 | CCC | CCT | Proline → Proline |

### Interpretation

All three nucleotide substitutions occur at the third nucleotide of their respective codons.

All three substitutions are synonymous because they encode the same amino acid, proline.

Therefore, these substitutions do not alter the predicted TP53 protein sequence.

### Verified Finding

The three coding-region substitutions identified in this comparison do not produce amino-acid changes in the predicted TP53 protein.

## Step 9: Final Conclusion

This study compared the TP53 mRNA sequences of *Homo sapiens* and *Pan troglodytes* using EMBOSS Needle.

The analysis showed 98.5% nucleotide identity, with 13 nucleotide substitutions and 25 gaps in the alignment. Three substitutions occurred within the annotated coding regions. Codon analysis confirmed that all three were synonymous and did not change the encoded amino acid.

 

**Overall, the results show strong conservation of the TP53 protein between the two species in the transcript records analysed.**


**Human TP53 Protein FASTA**

```fasta
>NP_000537.3 cellular tumor antigen p53 isoform a [Homo sapiens]
MEEPQSDPSVEPPLSQETFSDLWKLLPENNVLSPLPSQAMDDLMLSPDDIEQWFTEDPGPDEAPRMPEAA
PPVAPAPAAPTPAAPAPAPSWPLSSSVPSQKTYQGSYGFRLGFLHSGTAKSVTCTYSPALNKMFCQLAKT
CPVQLWVDSTPPPGTRVRAMAIYKQSQHMTEVVRRCPHHERCSDSDGLAPPQHLIRVEGNLRVEYLDDRN
TFRHSVVVPYEPPEVGSDCTTIHYNYMCNSSCMGGMNRRPILTIITLEDSSGNLLGRNSFEVRVCACPGR
DRRTEEENLRKKGEPHHELPPGSTKRALPNNTSSSPQPKKKPLDGEYFTLQIRGRERFEMFRELNEALEL
KDAQAGKEPGGSRAHSSHLKSKKGQSTSRHKKLMFKTEGPDSD
```
**Chimpanzee TP53 Protein FASTA**
```fasta
>XP_001172077.2 cellular tumor antigen p53 isoform X2 [Pan troglodytes]
MEEPQSDPSVEPPLSQETFSDLWKLLPENNVLSPLPSQAMDDLMLSPDDIEQWFTEDPGPDEAPRMPEAA
PPVAPAPAAPTPAAPAPAPSWPLSSSVPSQKTYQGSYGFRLGFLHSGTAKSVTCTYSPALNKMFCQLAKT
CPVQLWVDSTPPPGTRVRAMAIYKQSQHMTEVVRRCPHHERCSDSDGLAPPQHLIRVEGNLRVEYLDDRN
TFRHSVVVPYEPPEVGSDCTTIHYNYMCNSSCMGGMNRRPILTIITLEDSSGNLLGRNSFEVRVCACPGR
DRRTEEENLRKKGEPHHELPPGSTKRALPNNTSSSPQPKKKPLDGEYFTLQIRGRERFEMFRELNEALEL
KDAQAGKEPGGSRAHSSHLKSKKGQSTSRHKKLMFKTEGPDSD
```
## References

1. NCBI RefSeq Human TP53 mRNA: NM_000546.6
2. NCBI RefSeq Chimpanzee TP53 mRNA: XM_001172077.6
3. NCBI Human TP53 Protein: NP_000537.3
4. NCBI Chimpanzee TP53 Protein: XP_001172077.2
5. EMBOSS Needle: Pairwise Sequence Alignment

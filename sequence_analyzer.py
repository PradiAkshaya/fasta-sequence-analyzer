import csv
import sys
from pathlib import Path
from collections import Counter

def read_fasta(filename):
    sequences = []
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    sequences.append((header, "".join(sequence)))

                header = line[1:]
                sequence = []

            else:
                if header is None:
                    raise ValueError("Invalid FASTA: missing header")

                sequence.append(line.upper())

    if header is not None:
        sequences.append((header, "".join(sequence)))

    if not sequences:
        raise ValueError("No sequences found")

    return sequences

def analyze_sequence(header, sequence):
    counts = Counter(sequence)

    a = counts["A"]
    t = counts["T"]
    g = counts["G"]
    c = counts["C"]
    n = counts["N"]

    length = len(sequence)
    valid_bases = a + t + g + c

    gc_content = (
        ((g + c) / valid_bases) * 100
        if valid_bases > 0 else 0
    )

    return {
        "Sequence_ID": header.split()[0],
        "Length": length,
        "GC_Content_Percent": round(gc_content, 2),
        "A_Count": a,
        "T_Count": t,
        "G_Count": g,
        "C_Count": c,
        "N_Count": n,
        "Other_Count": length - a - t - g - c - n
    }

def main():
    if len(sys.argv) != 2:
        print("Usage: python sequence_analyzer.py input.fasta")
        return

    input_file = Path(sys.argv[1])

    if not input_file.is_file():
        print("Error: FASTA file not found.")
        return

    try:
        sequences = read_fasta(input_file)

        results = [
            analyze_sequence(header, sequence)
            for header, sequence in sequences
        ]

        output_file = "sequence_report.csv"

        with open(output_file, "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=results[0].keys()
            )
            writer.writeheader()
            writer.writerows(results)

        print("\nFASTA ANALYSIS COMPLETE")

        for result in results:
            print("\nSequence:", result["Sequence_ID"])
            print("Length:", result["Length"])
            print("GC Content:", result["GC_Content_Percent"], "%")
            print("Composition:",
                  "A =", result["A_Count"],
                  "T =", result["T_Count"],
                  "G =", result["G_Count"],
                  "C =", result["C_Count"],
                  "N =", result["N_Count"],
                  "Other =", result["Other_Count"])

        print("\nReport saved as:", output_file)

    except (ValueError, OSError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()


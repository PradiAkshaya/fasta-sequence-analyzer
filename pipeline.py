
from pathlib import Path
import subprocess
import sys
import csv

# ==============================
# PARAMETERS
# ==============================

INPUT_FILES = [
    "ecoli.fasta",
    "human_TP53.fasta",
    "chimpanzee_TP53.fasta"
]

OUTPUT_DIR = Path("results")

# ==============================
# CREATE OUTPUT FOLDER
# ==============================

OUTPUT_DIR.mkdir(exist_ok=True)

# ==============================
# RUN ANALYSIS PIPELINE
# ==============================

all_reports = []

for fasta_file in INPUT_FILES:

    input_path = Path(fasta_file)

    if not input_path.is_file():
        print("File not found:", fasta_file)
        sys.exit(1)

    print("\nProcessing:", fasta_file)

    output_file = OUTPUT_DIR / (input_path.stem + "_report.csv")
    generated_report = Path("sequence_report.csv")

    if generated_report.exists():
        generated_report.unlink()

    result = subprocess.run(
        [
            sys.executable,
            "sequence_analyzer.py",
            str(input_path)
        ],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("Analysis failed:", result.stderr)
        sys.exit(1)

    if not generated_report.exists():
        print("Report was not generated.")
        sys.exit(1)

    generated_report.replace(output_file)

    print("Saved:", output_file)

    all_reports.append(output_file)

# ==============================
# COMBINE INDIVIDUAL REPORTS
# ==============================

combined_file = OUTPUT_DIR / "combined_report.csv"

with open(combined_file, "w", newline="") as combined:

    writer = None

    for report in all_reports:

        with open(report, "r", newline="") as file:
            reader = csv.DictReader(file)

            if writer is None:
                writer = csv.DictWriter(
                    combined,
                    fieldnames=reader.fieldnames
                )
                writer.writeheader()

            writer.writerows(reader)

print("\nCombined report saved:", combined_file)

print("\nPIPELINE COMPLETED SUCCESSFULLY!")

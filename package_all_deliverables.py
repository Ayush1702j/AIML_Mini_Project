"""
Packages all 6 required submission deliverables into a unified ZIP archive.
"""

import os
import zipfile

OUTPUT_DIR = r"C:\Users\ayush\.gemini\antigravity\scratch\ai_practical_exam"
ZIP_PATH = os.path.join(OUTPUT_DIR, "CardioGuard_AI_Complete_Submission_Package.zip")

files_to_pack = [
    # 1. Source code & Notebook
    "heart_disease_practical_exam.ipynb",
    "train_and_evaluate.py",
    "models_from_scratch.py",
    "app.py",
    "rag_engine.py",
    "generate_large_dataset.py",
    "benchmark_scratch_vs_sklearn.py",
    "heart_disease_uci.csv",
    "heart_disease_large_10k.csv",
    "all_algorithms_benchmark.csv",
    "scratch_vs_sklearn_benchmark.csv",
    "evaluation_summary.json",
    "requirements.txt",
    "README.md",

    # 2. Readable code PDF
    "CardioGuard_AI_Source_Code.pdf",

    # 3. Project PPT
    "CardioGuard_AI_Presentation.pptx",

    # 4. Project report PDF
    "CardioGuard_AI_Project_Report.pdf",

    # 5. Editable DOCX & LaTeX
    "CardioGuard_AI_Project_Report.docx",
    "CardioGuard_AI_Project_Report.tex",

    # 6. Plagiarism report
    "Plagiarism_Report_CardioGuard_AI.pdf",
]

with zipfile.ZipFile(ZIP_PATH, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for f in files_to_pack:
        p = os.path.join(OUTPUT_DIR, f)
        if os.path.exists(p):
            zipf.write(p, arcname=f)
            print(f"Packed: {f} ({os.path.getsize(p)} bytes)")
        else:
            print(f"WARNING: Missing {f}")

print("\nFinal Submission Zip Created:", ZIP_PATH)
print("Total Archive Size:", os.path.getsize(ZIP_PATH), "bytes")

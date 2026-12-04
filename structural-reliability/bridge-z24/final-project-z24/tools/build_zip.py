# Builds deliverables/z24_source_code.zip with the code, data and results of the project (English version).
# Run from the project folder, after building the appendix:  python tools/build_zip.py

import os
import zipfile

ZIP_FILE = "deliverables/z24_source_code.zip"

# Folders that go in the zip with all their files
FOLDERS = ["data", "results", "tools", "appendix", "paper/figures", "paper/legacy-styles"]

# Single files that go in the zip
FILES = [
    # Notebooks: the English notebook (the one in the appendix) and paper_results.ipynb, which runs the
    # Spanish notebook z24_damage_detection.ipynb (same code) to write results/; the cache of each notebook
    "notebook/z24_damage_detection_en.ipynb",
    "notebook/paper_results.ipynb",
    "notebook/z24_damage_detection.ipynb",
    "notebook/cache/mlp_cross_validation_short.csv",
    "notebook/cache/mlp_cross_validation_short_en.csv",
    # Paper in English, bibliography, class and styles of Optica, and scripts of the figures
    "paper/z24_early_damage_detection_en.tex",
    "paper/references.bib",
    "paper/opticajnl.cls",
    "paper/opticajnl.bst",
    "paper/opticajnlnt.bst",
    "paper/jabbrv.sty",
    "paper/jabbrv-ltwa-all.ldf",
    "paper/jabbrv-ltwa-en.ldf",
    "paper/make_figures.py",
    "paper/make_results_figures.py",
    "requirements.txt",
    "README.md",
]

# Files that also go in the zip with another name: the PDF of the English notebook (appendix/notebook.pdf),
# next to the notebook
COPIES = [("appendix/notebook.pdf", "notebook/z24_damage_detection_en.pdf")]

# Folders and file endings that never go in the zip (checkpoints, Python caches and LaTeX build files)
SKIPPED_FOLDERS = [".ipynb_checkpoints", "__pycache__"]
SKIPPED_ENDINGS = [".pyc", ".aux", ".bbl", ".blg", ".fdb_latexmk", ".fls", ".log", ".out", ".synctex.gz"]


# True if a file must go in the zip
def is_included(path):
    parts = path.replace("\\", "/").split("/")
    for folder in SKIPPED_FOLDERS:
        if folder in parts:
            return False
    for ending in SKIPPED_ENDINGS:
        if path.endswith(ending):
            return False
    return True


# 1. List of files: (name in the zip, file in the project), sorted by the name in the zip
entries = []
for folder in FOLDERS:
    for current_folder, subfolders, file_names in os.walk(folder):
        for file_name in file_names:
            path = os.path.join(current_folder, file_name).replace("\\", "/")
            if is_included(path):
                entries.append((path, path))
for path in FILES:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing file for the zip: {path}")
    entries.append((path, path))
for path, name in COPIES:
    entries.append((name, path))
entries.sort()

# 2. Zip file, with the same folders as the project
os.makedirs("deliverables", exist_ok=True)
with zipfile.ZipFile(ZIP_FILE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for name, path in entries:
        archive.write(path, arcname=name)
        print(name)
print(f"{len(entries)} files in {ZIP_FILE} ({os.path.getsize(ZIP_FILE) / 1e6:.1f} MB)")

# Builds deliverables/z24_source_code.zip with the code, data and results of the project.
# Run from the project folder, after running the notebooks:  python tools/build_zip.py

import os
import zipfile

ZIP_FILE = "deliverables/z24_source_code.zip"

# Folders and files that go in the zip
FOLDERS = ["notebook", "data", "results", "tools"]
FILES = ["paper/make_figures.py", "paper/make_results_figures.py", "requirements.txt", "README.md"]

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


# 1. List of files
paths = []
for folder in FOLDERS:
    for current_folder, subfolders, file_names in os.walk(folder):
        for file_name in file_names:
            path = os.path.join(current_folder, file_name)
            if is_included(path):
                paths.append(path)
for path in FILES:
    paths.append(path)
paths.sort()

# 2. Zip file, with the same folders as the project
os.makedirs("deliverables", exist_ok=True)
with zipfile.ZipFile(ZIP_FILE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in paths:
        archive.write(path, arcname=path.replace("\\", "/"))
        print(path.replace("\\", "/"))
print(f"{len(paths)} files in {ZIP_FILE} ({os.path.getsize(ZIP_FILE) / 1e6:.1f} MB)")

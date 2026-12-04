# Builds deliverables/z24_source_code.zip: the English notebook, the two data files it reads and requirements.txt.
# Run from the project folder:  python tools/build_zip.py
# To use the zip: unzip it, install requirements.txt and run notebook/z24_damage_detection_en.ipynb from the
# notebook folder (it reads ../data/; the cross-validation of the neural network is calculated again, since the
# cache folder is not included).

import os
import zipfile

ZIP_FILE = "deliverables/z24_source_code.zip"

# Files that go in the zip, with the same folders as the project
FILES = [
    "notebook/z24_damage_detection_en.ipynb",
    "data/ems_natural_frequencies.csv",
    "data/ems_inventory.csv",
    "requirements.txt",
]

# 1. Check that every file exists
for path in FILES:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing file for the zip: {path}")

# 2. Zip file
os.makedirs("deliverables", exist_ok=True)
with zipfile.ZipFile(ZIP_FILE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in FILES:
        archive.write(path, arcname=path)
        print(path)
print(f"{len(FILES)} files in {ZIP_FILE} ({os.path.getsize(ZIP_FILE) / 1e6:.1f} MB)")

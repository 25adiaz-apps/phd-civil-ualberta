# Checks that the paper agrees with the notebook. Run from the project folder:  python tools/check_consistency.py
#   1. Each number of results/key_numbers.json (calculated by the notebooks) must appear in the .tex of the paper,
#      written with its decimals, in the part of the paper given by "paper_ref" (a table, a section or the abstract).
#   2. Each table and figure of the paper must have a row in appendix/mapping.csv (a block, or block "none" for
#      drawings and data documentation).
#   3. The cells listed in appendix/mapping.csv must have the header of their block in the notebook.
# The paper is not changed: the differences are written in appendix/consistency_report.md.

import csv
import json
import re

TEX_FILE = "paper/z24_early_damage_detection_en.tex"      # English version of the paper (the one submitted)
KEY_NUMBERS_FILE = "results/key_numbers.json"
MAPPING_FILE = "appendix/mapping.csv"
NOTEBOOK_FILE = "notebook/z24_damage_detection.ipynb"
REPORT_FILE = "appendix/consistency_report.md"

with open(TEX_FILE, encoding="utf-8") as file:
    tex = file.read()
with open(KEY_NUMBERS_FILE, encoding="utf-8") as file:
    key_numbers = json.load(file)

# key_numbers.json gives some parts of the paper by the title of their subsection in the Spanish version;
# this is the title of the same subsection in the English version
ENGLISH_SUBSECTION_TITLES = {"Limpieza de datos": "Data cleaning"}

# Commands that start a new part of the paper
HEADINGS = ["\\section", "\\subsection", "\\subsubsection", "\\begin{backmatter}", "\\appendix"]


# Position of the next heading after a position (or the end of the paper)
def next_heading(position):
    end = len(tex)
    for heading in HEADINGS:
        found = tex.find(heading, position)
        if found != -1 and found < end:
            end = found
    return end


# Part of the paper where a number is quoted
def part_of_paper(paper_ref):
    if paper_ref == "abstract":
        start = tex.find("\\begin{abstract}")
        end = tex.find("\\end{abstract}")
    elif paper_ref.startswith("tab:"):
        label = tex.find("\\label{" + paper_ref + "}")
        start = tex.rfind("\\begin{table", 0, label)
        end = tex.find("\\end{table", label)
    elif paper_ref.startswith("sec:"):
        start = tex.find("\\label{" + paper_ref + "}")
        end = next_heading(start)
    elif paper_ref.startswith("subsection:"):
        title = paper_ref[len("subsection:"):]
        if title in ENGLISH_SUBSECTION_TITLES:
            title = ENGLISH_SUBSECTION_TITLES[title]
        start = tex.find("\\subsection{" + title + "}")
        end = next_heading(start + 1)
    else:
        raise ValueError(f"Unknown paper_ref: {paper_ref}")
    if start == -1 or end == -1:
        raise ValueError(f"Part of the paper not found: {paper_ref}")
    # Without the math signs and the LaTeX spaces, so that "$-0.123$" reads "-0.123"
    text = tex[start:end]
    text = text.replace("$", "").replace("\\,", "").replace("~", " ")
    return text


# ---------------------------------------------------------------
# 1. Numbers of key_numbers.json in the paper
# ---------------------------------------------------------------
found = []
not_found = []
for name in key_numbers:
    entry = key_numbers[name]
    written = f"{entry['value']:.{entry['decimals']}f}"
    if float(written) == 0:
        written = written.replace("-", "")        # "-0.000" is written "0.000"
    # The number must not be part of a longer number (no digit or point before it, no digit after it)
    pattern = r"(?<![\d.])" + re.escape(written) + r"(?!\d)"
    if re.search(pattern, part_of_paper(entry["paper_ref"])):
        found.append(name)
    else:
        not_found.append((name, written, entry["paper_ref"]))

# ---------------------------------------------------------------
# 2. Tables and figures of the paper with a block in mapping.csv
# ---------------------------------------------------------------
# Numbers of the tables and figures: order of their environments in the .tex
paper_items = []
table_number = 0
figure_number = 0
for match in re.finditer(r"\\begin\{(table|figure)\*?\}", tex):
    end = tex.find("\\end{" + match.group(1), match.start())
    label = re.search(r"\\label\{([^}]*)\}", tex[match.start():end])
    if match.group(1) == "table":
        table_number = table_number + 1
        paper_items.append((f"Table {table_number}", label.group(1)))
    else:
        figure_number = figure_number + 1
        paper_items.append((f"Fig. {figure_number}", label.group(1)))

mapping_rows = []
with open(MAPPING_FILE, encoding="utf-8") as file:
    for row in csv.DictReader(file):
        mapping_rows.append(row)

items_with_block = []
for row in mapping_rows:
    for item in row["paper_items"].split("; "):
        if item != "" and item not in items_with_block:
            items_with_block.append(item)

items_without_block = []
for item, label in paper_items:
    if item not in items_with_block:
        items_without_block.append((item, label))

# Tables and figures without code in the notebook (rows of mapping.csv with block "none")
items_without_code = []
for row in mapping_rows:
    if row["block"] == "none":
        items_without_code.append((row["paper_items"], row["notebook_section"]))

# ---------------------------------------------------------------
# 3. Cells of mapping.csv against the headers of the notebook
# ---------------------------------------------------------------
with open(NOTEBOOK_FILE, encoding="utf-8") as file:
    notebook = json.load(file)
wrong_cells = []
for row in mapping_rows:
    if row["notebook_cells"] == "":
        continue                                  # drawings and data documentation: no cells
    for number in row["notebook_cells"].split(" "):
        cell = notebook["cells"][int(number)]
        source = "".join(cell["source"])
        header = f"# [{row['block']}] Paper Section {row['paper_section']} "
        tags = cell["metadata"].get("tags", [])
        if cell["cell_type"] != "code" or not source.startswith(header) or row["tag"] not in tags:
            wrong_cells.append((number, row["block"], row["tag"]))

# ---------------------------------------------------------------
# 4. Report
# ---------------------------------------------------------------
lines = ["# Consistency report", ""]
lines.append(f"Paper: `{TEX_FILE}`. Numbers: `{KEY_NUMBERS_FILE}`. Correspondence: `{MAPPING_FILE}`.")
lines.append("")
lines.append("## 1. Numbers of the notebook in the paper")
lines.append("")
lines.append(f"{len(found)} of {len(key_numbers)} numbers appear in the paper as calculated.")
lines.append("")
if len(not_found) > 0:
    lines.append("Numbers not found, written with the decimals of the paper, in the part of the paper where they are "
                 "quoted (check the text: the paper may give a different value, round it differently or describe "
                 "it in words):")
    lines.append("")
    lines.append("| Number | Notebook value | Part of the paper |")
    lines.append("|---|---|---|")
    for name, written, paper_ref in not_found:
        lines.append(f"| `{name}` | {written} | `{paper_ref}` |")
    lines.append("")
lines.append("## 2. Tables and figures of the paper without a row in mapping.csv")
lines.append("")
if len(items_without_block) == 0:
    lines.append("All the tables and figures have a row in mapping.csv.")
else:
    for item, label in items_without_block:
        lines.append(f"- {item} (`{label}`)")
lines.append("")
if len(items_without_code) > 0:
    lines.append("Tables and figures without code in the notebook (block \"none\" in mapping.csv):")
    lines.append("")
    for item, source in items_without_code:
        lines.append(f"- {item}: {source}")
    lines.append("")
lines.append("## 3. Cells of mapping.csv without the header or tag of their block")
lines.append("")
if len(wrong_cells) == 0:
    lines.append("All the cells agree with the notebook.")
else:
    for number, block, tag in wrong_cells:
        lines.append(f"- Cell {number}: block {block}, tag {tag}")
lines.append("")

with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(lines))
print(f"Numbers found: {len(found)} of {len(key_numbers)}; not found: {len(not_found)}")
print(f"Tables and figures without a row in mapping.csv: {len(items_without_block)}")
print(f"Cells that do not agree with the notebook: {len(wrong_cells)}")
print(f"Report written in {REPORT_FILE}")

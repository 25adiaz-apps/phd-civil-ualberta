# Builds appendix/appendix_code.tex from the code cells of notebook/z24_damage_detection.ipynb tagged "appendix".
# Run from the project folder:  python tools/build_appendix.py
# Each code cell starts with a header "# [A.n] Paper Section X.Y – description"; the cells are grouped by block
# (A.1, A.2, ...) in the order of the sections of the paper, and inside each block in the order of the notebook.
# Only the code goes to the appendix: no outputs and no figures.

import json

NOTEBOOK_FILE = "notebook/z24_damage_detection.ipynb"
OUTPUT_FILE = "appendix/appendix_code.tex"

# Blocks of the appendix: number, title and section of the paper (same as appendix/mapping.csv)
BLOCKS = [
    ("A.1", "Data loading", "2.A"),
    ("A.2", "Data cleaning", "2.B"),
    ("A.3", "Test sets and folds", "2.C"),
    ("A.4", "Input variables: temperature history and freezing index", "2.D.1"),
    ("A.5", "Linear regression", "2.D.2"),
    ("A.6", "Neural network", "2.D.2"),
    ("A.7", "One-standard-error rule", "2.D.3"),
    ("A.8", "Mahalanobis distance, EWMA and alarm limit", "2.E"),
    ("A.9", "Evaluation with the test sets and ROC curve", "3.D"),
    ("A.10", "Comparison with the linear regression", "3.E"),
]

# Characters that are not plain ASCII and how LaTeX writes them inside the code listings
SPECIAL_CHARACTERS = {
    "á": r"{\'a}", "é": r"{\'e}", "í": r"{\'i}", "ó": r"{\'o}", "ú": r"{\'u}", "ñ": r"{\~n}",
    "Á": r"{\'A}", "É": r"{\'E}", "Í": r"{\'I}", "Ó": r"{\'O}", "Ú": r"{\'U}", "ü": r"{\"u}",
    "°": r"{\textdegree}", "λ": r"{$\lambda$}", "α": r"{$\alpha$}", "β": r"{$\beta$}", "θ": r"{$\theta$}",
    "μ": r"{$\mu$}", "²": r"{$^2$}", "−": r"{$-$}", "–": r"{--}", "—": r"{---}", "≥": r"{$\geq$}",
    "≤": r"{$\leq$}", "×": r"{$\times$}", "·": r"{$\cdot$}", "→": r"{$\rightarrow$}",
}

# ---------------------------------------------------------------
# 1. Code cells tagged "appendix", grouped by block
# ---------------------------------------------------------------
with open(NOTEBOOK_FILE, encoding="utf-8") as file:
    notebook = json.load(file)

cells_of_block = {}
for block, title, section in BLOCKS:
    cells_of_block[block] = []

cell_number = 0
for cell in notebook["cells"]:
    if cell["cell_type"] == "code":
        source = "".join(cell["source"])
        tags = cell["metadata"].get("tags", [])
        # The block is written in the header of the cell: "# [A.n] Paper Section ..."
        first_line = source.split("\n")[0]
        if not first_line.startswith("# [A."):
            raise ValueError(f"Cell {cell_number} has no header: {first_line}")
        block = first_line[3:first_line.index("]")]
        if block not in cells_of_block:
            raise ValueError(f"Cell {cell_number}: unknown block {block}")
        if "appendix" in tags:
            cells_of_block[block].append((cell_number, source))
        elif "plot-only" not in tags:
            raise ValueError(f"Cell {cell_number} has neither the tag 'appendix' nor 'plot-only'")
    cell_number = cell_number + 1

# ---------------------------------------------------------------
# 2. Special characters used in the code (each must have a LaTeX equivalent)
# ---------------------------------------------------------------
used_characters = []
for block, title, section in BLOCKS:
    for number, source in cells_of_block[block]:
        for character in source:
            if ord(character) > 127 and character not in used_characters:
                if character not in SPECIAL_CHARACTERS:
                    raise ValueError(f"Character {character!r} in cell {number} has no LaTeX equivalent")
                used_characters.append(character)

literate = ""
for character in used_characters:
    literate = literate + f"{{{character}}}{{{SPECIAL_CHARACTERS[character]}}}1 "

# ---------------------------------------------------------------
# 3. LaTeX file: style of the listings, then one subsection per block with the code of its cells
# ---------------------------------------------------------------
lines = []
lines.append("% Generated automatically by tools/build_appendix.py from notebook/z24_damage_detection.ipynb.")
lines.append("% Do not edit by hand: change the notebook and run the script again.")
lines.append(r"\lstset{language=Python, basicstyle=\ttfamily\fontsize{8}{9.5}\selectfont, numbers=left,")
lines.append(r"  numberstyle=\tiny, numbersep=6pt, breaklines=true, breakatwhitespace=false, columns=fullflexible,")
lines.append(r"  keepspaces=true, showstringspaces=false, frame=lines, framesep=3pt, xleftmargin=12pt,")
lines.append(r"  aboveskip=6pt, belowskip=6pt, upquote=true,")
lines.append(r"  postbreak=\mbox{\textcolor{gray}{$\hookrightarrow$}\space},")
lines.append("  literate=" + literate + "}")
# Subsection without number whose label gives "A.n" in \ref
lines.append(r"\makeatletter")
lines.append(r"\newcommand{\appendixblock}[2]{\subsection*{#1\quad #2}\phantomsection\def\@currentlabel{#1}}")
lines.append(r"\makeatother")
lines.append("")
for block, title, section in BLOCKS:
    label = "app:" + block.replace(".", "")
    lines.append(rf"\appendixblock{{{block}}}{{{title} (Paper Section {section})}}\label{{{label}}}")
    for number, source in cells_of_block[block]:
        lines.append(rf"\begin{{lstlisting}}[title={{\footnotesize Notebook cell {number}}}]")
        lines.append(source.rstrip("\n"))
        lines.append(r"\end{lstlisting}")
    lines.append("")

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(lines) + "\n")

total = 0
for block, title, section in BLOCKS:
    print(f"{block}: {len(cells_of_block[block])} cells")
    total = total + len(cells_of_block[block])
print(f"{total} cells written in {OUTPUT_FILE}")

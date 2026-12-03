# Builds the appendix of the paper from the executed notebook notebook/z24_damage_detection.ipynb.
# Run from the project folder, after running the notebook:  python tools/build_appendix.py
#   1. Exports the notebook to PDF with ../export_pdf.py (the export script of bridge-z24), with the parameters
#      written in that script: margins, fonts, hidden code of the cells tagged "hide-input"... Only the notebook,
#      the output file and the page size (Letter, the size of the paper) are given here; the script is not changed.
#   2. Finds the page of the PDF where each block "A.n – ..." starts.
#   3. Writes two versions of the appendix; the paper uses the first one (\input{../appendix/appendix_code.tex}):
#        appendix/appendix_code.tex       the pages of the PDF of the notebook (package pdfpages), with the label
#                                         app:An of each block on the page where it starts
#        appendix/appendix_code_only.tex  previous version: only the code of the cells tagged "appendix", grouped
#                                         by block in the order of the paper, written with the package listings
# Needs Chrome or Edge (for export_pdf.py) and pdftotext (MiKTeX or Git).

import importlib.util
import json
import os
import subprocess

NOTEBOOK_FILE = "notebook/z24_damage_detection.ipynb"
EXPORT_SCRIPT = "../export_pdf.py"
NOTEBOOK_PDF = "appendix/notebook.pdf"
NOTEBOOK_PDF_FROM_PAPER = "../appendix/notebook.pdf"      # the paper is compiled in the paper folder
FULL_FILE = "appendix/appendix_code.tex"
CODE_ONLY_FILE = "appendix/appendix_code_only.tex"

# Blocks of the appendix: number, title and section of the paper (same as appendix/mapping.csv)
BLOCKS = [
    ("A.1", "Data loading", "2.A"),
    ("A.2", "Data cleaning", "2.B"),
    ("A.3", "Test sets and folds", "2.C"),
    ("A.4", "Input variables: temperature history and freezing index", "2.D.1"),
    ("A.5", "Linear regression", "2.D.2"),
    ("A.6", "Neural network", "2.D.2"),
    ("A.7", "One-standard-error rule", "2.D.3"),
    ("A.8", "Mahalanobis distance, EWMA and alarm limit", "2.E and 3.D"),
    ("A.9", "Evaluation with the test sets and ROC curve", "3.E"),
    ("A.10", "Comparison with the linear regression", "3.F"),
    ("A.11", "Residuals of the models by temperature zone", "3.B"),
    ("A.12", "Chosen networks: fit error and training without the square root of the freezing index", "3.C"),
]

# Characters that are not plain ASCII and how LaTeX writes them inside the code listings (code-only version)
LISTING_CHARACTERS = {
    "á": r"{\'a}", "é": r"{\'e}", "í": r"{\'i}", "ó": r"{\'o}", "ú": r"{\'u}", "ñ": r"{\~n}",
    "Á": r"{\'A}", "É": r"{\'E}", "Í": r"{\'I}", "Ó": r"{\'O}", "Ú": r"{\'U}", "ü": r"{\"u}",
    "°": r"{\textdegree}", "λ": r"{$\lambda$}", "α": r"{$\alpha$}", "β": r"{$\beta$}", "θ": r"{$\theta$}",
    "μ": r"{$\mu$}", "²": r"{$^2$}", "−": r"{$-$}", "–": r"{--}", "—": r"{---}", "≥": r"{$\geq$}",
    "≤": r"{$\leq$}", "×": r"{$\times$}", "·": r"{$\cdot$}", "→": r"{$\rightarrow$}",
    "√": r"{$\surd$}",
}

# ---------------------------------------------------------------
# 1. PDF of the notebook with export_pdf.py
# ---------------------------------------------------------------
specification = importlib.util.spec_from_file_location("export_pdf", EXPORT_SCRIPT)
export_pdf = importlib.util.module_from_spec(specification)
specification.loader.exec_module(export_pdf)
export_pdf.NOTEBOOK = os.path.abspath(NOTEBOOK_FILE)      # absolute paths: the script resolves relative paths
export_pdf.OUTPUT = os.path.abspath(NOTEBOOK_PDF)         # from its own folder
# Same page size as the paper (Letter): \includepdf then inserts each page without reducing it, and the margins of
# export_pdf.py stay as they are on the four sides (an A4 page would be reduced to 94 % to fit in a Letter page)
export_pdf.PAGE_SIZE = "Letter"
# Spacing of the appendix: no space above the cells, the outputs and the title, and the space between cells only
# below each one, so that a page starts right at the top margin whatever its first element is
APPENDIX_CSS = """
    .jp-Cell { padding: 0 !important; margin: 0 0 4px 0 !important; }
    .jp-OutputArea-output, .jp-RenderedImage, .jp-RenderedMarkdown, .jp-RenderedHTMLCommon {
        padding-top: 0 !important; margin-top: 0 !important;
    }
    .jp-RenderedHTMLCommon > *:first-child { margin-top: 0 !important; }
    .jp-RenderedHTMLCommon h1 { margin-top: 0 !important; }
    .jp-RenderedHTMLCommon h2 { margin-top: 0.4em !important; margin-bottom: 0.2em !important; }
"""
export_pdf.EXTRA_CSS = export_pdf.EXTRA_CSS + APPENDIX_CSS
export_pdf.main()

# ---------------------------------------------------------------
# 2. Page where each block starts: the first page whose text has the heading "A.n – "
# ---------------------------------------------------------------
information = subprocess.run(["pdfinfo", NOTEBOOK_PDF], capture_output=True, text=True).stdout
n_pages = 0
for line in information.split("\n"):
    if line.startswith("Pages:"):
        n_pages = int(line.split()[1])

page_texts = []
for page in range(1, n_pages + 1):
    text = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-enc", "UTF-8", NOTEBOOK_PDF, "-"],
                          capture_output=True).stdout.decode("utf-8")
    page_texts.append(text)

start_page = {}
for block, title, section in BLOCKS:
    for page in range(1, n_pages + 1):
        if block + " – " in page_texts[page - 1]:
            start_page[block] = page
            break
    if block not in start_page:
        raise ValueError(f"The heading of block {block} was not found in {NOTEBOOK_PDF}")

# ---------------------------------------------------------------
# 3. appendix_code.tex: the pages of the PDF, with the label of each block on its first page
# ---------------------------------------------------------------
lines = []
lines.append("% Generated automatically by tools/build_appendix.py: pages of the PDF of the notebook")
lines.append("% (exported with export_pdf.py). Do not edit by hand: run the notebook and the script again.")
lines.append(r"\makeatletter")
lines.append(r"\newcommand{\appendixlabel}[2]{\phantomsection\def\@currentlabel{#1}\label{#2}}")
lines.append(r"\makeatother")

# Labels of each page (several blocks can start on the same page)
labels_of_page = {}
for block, title, section in BLOCKS:
    page = start_page[block]
    label = r"\appendixlabel{" + block + "}{app:" + block.replace(".", "") + "}"
    labels_of_page[page] = labels_of_page.get(page, "") + label

# Pages without labels are included together; a page with labels is included alone, with its labels
page = 1
while page <= n_pages:
    if page in labels_of_page:
        lines.append(r"\includepdf[pages=" + str(page) + r", pagecommand={\thispagestyle{empty}"
                     + labels_of_page[page] + "}]{" + NOTEBOOK_PDF_FROM_PAPER + "}")
        page = page + 1
    else:
        last = page
        while last + 1 <= n_pages and last + 1 not in labels_of_page:
            last = last + 1
        lines.append(r"\includepdf[pages=" + str(page) + "-" + str(last) + "]{" + NOTEBOOK_PDF_FROM_PAPER + "}")
        page = last + 1

with open(FULL_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(lines) + "\n")

# ---------------------------------------------------------------
# 4. appendix_code_only.tex: only the code of the "appendix" cells, by block in the order of the paper
# ---------------------------------------------------------------
with open(NOTEBOOK_FILE, encoding="utf-8") as file:
    notebook = json.load(file)

cells_of_block = {}
for block, title, section in BLOCKS:
    cells_of_block[block] = []
used_characters = []
for cell_number in range(len(notebook["cells"])):
    cell = notebook["cells"][cell_number]
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    # The block is written in the header of the cell: "# [A.n] Paper Section ..."
    first_line = source.split("\n")[0]
    if not first_line.startswith("# [A."):
        raise ValueError(f"Cell {cell_number} has no header: {first_line}")
    block = first_line[3:first_line.index("]")]
    if block not in cells_of_block:
        raise ValueError(f"Cell {cell_number}: unknown block {block}")
    tags = cell["metadata"].get("tags", [])
    if "appendix" in tags:
        cells_of_block[block].append((cell_number, source))
        for character in source:
            if ord(character) > 127 and character not in used_characters:
                if character not in LISTING_CHARACTERS:
                    raise ValueError(f"Character {character!r} in cell {cell_number} has no LaTeX equivalent")
                used_characters.append(character)
    elif "plot-only" not in tags:
        raise ValueError(f"Cell {cell_number} has neither the tag 'appendix' nor 'plot-only'")

literate = ""
for character in used_characters:
    literate = literate + f"{{{character}}}{{{LISTING_CHARACTERS[character]}}}1 "

lines = []
lines.append("% Generated automatically by tools/build_appendix.py from notebook/z24_damage_detection.ipynb.")
lines.append("% Code-only version of the appendix: to use it, \\input this file in the paper instead of appendix_code.tex.")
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
with open(CODE_ONLY_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(lines) + "\n")

print(f"{NOTEBOOK_PDF}: {n_pages} pages")
for block, title, section in BLOCKS:
    print(f"  {block} starts on page {start_page[block]}")
print(f"{FULL_FILE}: pages of {NOTEBOOK_PDF}; {CODE_ONLY_FILE}: code of the 'appendix' cells")

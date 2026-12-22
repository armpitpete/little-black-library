#!/usr/bin/env python3
"""Build the Little Black Library Volume 001 proof using Pandoc and XeLaTeX."""
from pathlib import Path
import subprocess, re, hashlib, json

HERE = Path(__file__).resolve().parent
VOLUME = HERE.parent
ASSETS = HERE / "assets"
PDF = HERE / "volume-001-proof.pdf"

def run(args):
    r = subprocess.run(args, cwd=HERE, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("$ " + " ".join(map(str, args)) + "\n" + r.stdout[-5000:] + "\n" + r.stderr[-2000:])
    return r.stdout

source = (VOLUME / "manuscript.md").read_text(encoding="utf-8")
parts = source.split("\n---\n")
if len(parts) < 3:
    raise SystemExit("Unexpected manuscript structure.")
paragraphs = [p.strip() for p in re.split(r"\n\s*\n", parts[1].strip()) if p.strip()]
if len(paragraphs) != 34 or not paragraphs[0].startswith("It "):
    raise SystemExit(f"Accepted manuscript structure changed: {len(paragraphs)} paragraphs.")
for name in ("landscape-woodcut.png", "ornamental-initial.png", "floral-rule-top.png", "floral-rule-bottom.png"):
    if not (ASSETS / name).is_file():
        raise SystemExit(f"Missing design asset: {name}")
note_path = HERE / "edition-note.md"
if not note_path.is_file():
    raise SystemExit("Missing production edition note.")

lua = HERE / "smallcaps.lua"
def pandoc_tex(md, stem):
    md_path, tex_path = HERE / f"{stem}.md", HERE / f"{stem}.tex"
    md_path.write_text(md, encoding="utf-8")
    run(["pandoc", "--from=markdown-smart", "--to=latex", "--lua-filter", str(lua), "--wrap=none", str(md_path), "-o", str(tex_path)])
    return tex_path.read_text(encoding="utf-8")

first = pandoc_tex(paragraphs[0][2:].lstrip(), "opening-paragraph")
body = pandoc_tex("\n\n".join(paragraphs[1:]), "body")
body = body.replace(r"\emph{FINIS.}", r"\begin{center}\textit{\textsc{F I N I S.}}\end{center}")
note = pandoc_tex(note_path.read_text(encoding="utf-8"), "edition-note")

template = r"""\documentclass[10pt,twoside,openright]{book}
\usepackage[paperwidth=110mm,paperheight=178mm,inner=15mm,outer=11mm,top=13mm,bottom=14mm,headheight=11pt,headsep=4mm,footskip=8mm]{geometry}
\usepackage{fontspec}
\setmainfont{EB Garamond}
\usepackage{microtype}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{pagecolor}
\usepackage{lettrine}
\usepackage{fancyhdr}
\usepackage{setspace}
\usepackage{titlesec}
\usepackage{ragged2e}
\usepackage{hyperref}
\usepackage{bookmark}
\usepackage{needspace}
\usepackage{calc}
\setstretch{1.12}
\setlength{\parindent}{3.5mm}
\setlength{\parskip}{0pt}
\setlength{\emergencystretch}{1.5em}
\setlength{\hfuzz}{1pt}
\widowpenalty=10000
\clubpenalty=10000
\displaywidowpenalty=10000
\brokenpenalty=5000
\raggedbottom
\setcounter{secnumdepth}{-1}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE]{\footnotesize\textsc{A Modest Proposal}}
\fancyhead[RO]{\footnotesize\textsc{Jonathan Swift}}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.2pt}
\renewcommand{\footrulewidth}{0pt}
\hypersetup{pdftitle={A Modest Proposal},pdfauthor={Jonathan Swift},pdfsubject={1729 text, Little Black Library 001},pdfkeywords={Jonathan Swift, 1729, Little Black Library},hidelinks}
\begin{document}
% Front-cover proof only. Spine and back wrap await measured binding dimensions.
\thispagestyle{empty}
\pagecolor{black}
\vspace*{13mm}
\begin{center}
{\color{white}\small\textsc{The Little Black Library}}\\[3mm]
{\color{white}\footnotesize 001}\\[20mm]
{\color{white}\rule{.82\linewidth}{0.6pt}}\\[17mm]
{\color{white}\fontsize{25}{29}\selectfont A Modest\\[1mm] Proposal}\\[12mm]
{\color{white}\large\textsc{Jonathan Swift}}\\[3mm]
{\color{white}\small 1729}\\[17mm]
{\color{white}\rule{.82\linewidth}{0.6pt}}
\end{center}
\vfill
\clearpage
\pagecolor{white}
\thispagestyle{empty}\null\clearpage
\thispagestyle{empty}
\vspace*{5mm}
\begin{center}
\includegraphics[width=.88\linewidth]{assets/floral-rule-top.png}\\[8mm]
{\fontsize{22}{26}\selectfont A Modest Proposal}\\[6mm]
{\large For preventing the}\\[2mm]
{\Large Children of Poor People}\\[2mm]
{\large From being a Burthen to}\\[1mm]
{\large Their Parents or Country,}\\[3mm]
{\large and for making them Beneficial to the}\\[1mm]
{\Large Publick.}\\[9mm]
{\large By Dr. Swift.}\\[10mm]
\includegraphics[width=.76\linewidth]{assets/floral-rule-bottom.png}\\[9mm]
{\small Dublin, Printed by S. Harding;}\\[2mm]
{\small London, Re-printed; and sold by J. Roberts}\\
{\small in Warwick-lane, and the Pamphlet-Shops.}\\[4mm]
{\small M.DCC.XXIX.}
\end{center}
\clearpage
\thispagestyle{empty}\null\clearpage
\setcounter{page}{1}
\pagestyle{fancy}
\begin{center}
\includegraphics[width=.96\linewidth]{assets/landscape-woodcut.png}
\end{center}
\vspace{1.5mm}
\noindent\lettrine[lines=3,lhang=0.08,nindent=0pt,findent=1pt]{\includegraphics[height=3.1\baselineskip]{assets/ornamental-initial.png}}{t} $FIRST
$BODY
\clearpage
\thispagestyle{plain}
\begin{center}
\vspace*{4mm}
{\Large\textsc{A Note on This Edition}}
\end{center}
\vspace{5mm}
$NOTE
\end{document}
"""
tex = template.replace("$FIRST", first).replace("$BODY", body).replace("$NOTE", note)
tex_path = HERE / "volume-001-proof.tex"
tex_path.write_text(tex, encoding="utf-8")
for _ in range(2):
    run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "-output-directory", str(HERE), str(tex_path)])
info = run(["pdfinfo", str(PDF)])
fonts = run(["pdffonts", str(PDF)])
all_text = run(["pdftotext", "-layout", str(PDF), "-"])
body_text = run(["pdftotext", "-layout", "-f", "5", "-l", "15", str(PDF), "-"])
lines = []
for page in body_text.split("\f"):
    for line in page.splitlines():
        if "Jonathan Swift" in line or "A Modest Proposal" in line or re.fullmatch(r"\s*\d+\s*", line):
            continue
        lines.append(line)
pdf_text = re.sub(r"-\s*\n\s*(?=[a-z])", "", "\n".join(lines))
pdf_text = re.sub(r"F\s+I\s+N\s+I\s+S", "FINIS", pdf_text)
pdf_text = "I " + pdf_text.strip()
pdf_text = re.sub(r"\bI\s+t\s+is\b", "It is", pdf_text)
plain_body = re.sub(r"[*_]", "", parts[1].strip())
def words(s):
    return [x.lower().replace("’", "'") for x in re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?", s)]
expected, actual = words(plain_body), words(pdf_text)
if actual[:2] == ["i", "t"]:
    actual = ["it"] + actual[2:]
def punctuation(s):
    s = s.replace("’", "'")
    s = re.sub(r"[*_]", "", s)
    return re.sub(r"[\w\s-]", "", s)
punctuation_match = punctuation(plain_body) == punctuation(pdf_text)
font_entries = [line for line in fonts.splitlines()[2:] if line.strip()]
log = (HERE / "volume-001-proof.log").read_text(errors="replace")
smallcap_tex = (HERE / "body.tex").read_text(encoding="utf-8")
checks = {
    "page_count": int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1)),
    "page_size": re.search(r"^Page size:\s+(.+)$", info, re.M).group(1),
    "all_fonts_embedded": bool(font_entries) and all(re.search(r"\byes\s+yes\s+yes\b", line) for line in font_entries),
    "essay_word_count": len(expected),
    "pdf_word_count": len(actual),
    "word_sequence_matches_manuscript": expected == actual,
    "punctuation_sequence_matches_ignoring_line_end_hyphenation": punctuation_match,
    "small_caps_marked": {w: (r"\textsc{" + w + "}") in smallcap_tex for w in ("Ireland", "Laplanders", "Topinamboo", "England")},
    "edition_note_heading_once": all_text.count("A Note on This Edition") == 1,
    "overfull_hbox_count": len(re.findall(r"Overfull \\hbox", log)),
    "missing_character_count": len(re.findall(r"Missing character", log)),
    "pdf_bytes": PDF.stat().st_size,
    "pdf_sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
}
(HERE / "build-report.json").write_text(json.dumps(checks, indent=2), encoding="utf-8")
(HERE / "build-report.txt").write_text(info + "\n\n" + fonts + "\n\nCHECKS\n" + json.dumps(checks, indent=2), encoding="utf-8")
if not checks["word_sequence_matches_manuscript"] or not checks["punctuation_sequence_matches_ignoring_line_end_hyphenation"] or not checks["all_fonts_embedded"] or checks["overfull_hbox_count"] or checks["missing_character_count"]:
    raise SystemExit("Production preflight failed; inspect build-report.json.")
print(json.dumps(checks, indent=2))

# -*- coding: utf-8 -*-
"""Build clean PDF livrable v1.2 (rapport + annexe SRC)."""
import markdown
import pathlib
import subprocess
import sys

base = pathlib.Path(__file__).resolve().parent
out_html = base / "Rapport_Djamo_Sumeria_v1.4.html"
out_pdf = base / "Rapport_Djamo_Sumeria_v1.4.pdf"

files = [
    "Synthese_executive.md",
    "Introduction.md",
    "Chapitre_01_Presentation_environnement.md",
    "Chapitre_02_Modeles_economiques.md",
    "Chapitre_03_Innovation_technologique.md",
    "Chapitre_04_Creation_de_valeur.md",
    "Chapitre_05_Analyse_financiere.md",
    "Chapitre_06_Cadres_reglementaires.md",
    "Chapitre_07_Comparaison_strategique.md",
    "Conclusion.md",
    "Annexe_B_Limites_methodologiques.md",
    "Annexe_A_Registre_des_sources.md",
]

parts = []
for f in files:
    text = (base / f).read_text(encoding="utf-8")
    # Strip internal workspace paths from deliverable prose if any remain
    body = markdown.markdown(
        text, extensions=["tables", "fenced_code", "nl2br", "sane_lists"]
    )
    parts.append(f'<section class="chapter">{body}</section>')

css = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
html { font-size: 10pt; }
body { font-family: "Segoe UI", Calibri, Arial, sans-serif; color: #111; line-height: 1.42; }
h1 { font-size: 16pt; color: #0b3d5c; border-bottom: 1.5px solid #0b3d5c; padding-bottom: 5px; margin-top: 0; }
h2 { font-size: 12pt; color: #0b3d5c; margin-top: 1.1em; }
h3 { font-size: 11pt; color: #245e7a; }
blockquote { border-left: 3px solid #c5d6e0; margin: 0.7em 0; padding: 0.35em 0.7em; background: #f7fafc; }
table { border-collapse: collapse; width: 100%; margin: 0.7em 0; font-size: 8pt; }
th, td { border: 1px solid #bcc8d1; padding: 3px 5px; vertical-align: top; word-break: break-word; }
th { background: #e8f1f6; color: #0b3d5c; text-align: left; }
code { font-size: 8pt; }
pre { font-size: 7.5pt; background: #f4f6f8; padding: 6px; white-space: pre-wrap; }
.cover { page-break-after: always; text-align: center; padding-top: 40mm; }
.cover h1 { border: none; font-size: 20pt; }
.cover .sub { font-size: 11pt; color: #444; margin-top: 10px; }
.cover .meta { margin-top: 36px; font-size: 10pt; line-height: 1.65; }
.cover .note { margin-top: 28px; font-size: 8.5pt; color: #555; max-width: 145mm; margin-left: auto; margin-right: auto; text-align: left; }
section.chapter { page-break-before: always; }
section.chapter:first-of-type { page-break-before: avoid; }
"""

cover = """
<div class="cover">
  <h1>Étude comparative Djamo × Sumeria</h1>
  <p class="sub">Contribution de l’innovation technologique à la création de valeur<br>
  dans deux environnements réglementaires</p>
  <div class="meta">
    <p><strong>Mohamed Ndiaye</strong> — Finance, business, stratégie</p>
    <p><strong>Samuel Ouattara</strong> — Technologie, réglementation, environnement</p>
    <p>ECE Paris — Bachelor Informatique</p>
    <p>Étude indépendante collective — Livrable <strong>v1.4</strong></p>
    <p>11 décembre 2026</p>
  </div>
  <p class="note"><strong>Méthode.</strong> Sources publiques (annexe A, SRC-001 à SRC-065).
  Trois niveaux : capacité · valeur proposée · impact mesuré (ce dernier non établi).
  Absences documentées — pas inventées — en <strong>annexe B</strong> (Infolegale KO, asymétrie CA, écart BGFI/Ecobank, DSP3 non applicable).
  Hypothèse : partiellement confirmée, clause par clause.</p>
</div>
"""

doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<title>Rapport Djamo × Sumeria — v1.4</title>
<style>{css}</style>
</head>
<body>
{cover}
{''.join(parts)}
</body>
</html>
"""

out_html.write_text(doc, encoding="utf-8")
print("HTML:", out_html)

# regenerate annex with SRC-063
import csv
reg = base.parent / "04_REGISTRE_DES_SOURCES" / "registre_sources.csv"
# already written earlier; rebuild quickly
rows = list(csv.DictReader(reg.open(encoding="utf-8")))
print("SRC rows:", len(rows))

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
cmd = [
    chrome,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={out_pdf}",
    out_html.as_uri(),
]
r = subprocess.run(cmd, capture_output=True, text=True)
print("returncode:", r.returncode)
if out_pdf.exists():
    print("PDF OK:", out_pdf, "bytes=", out_pdf.stat().st_size)
else:
    print("PDF MISSING", file=sys.stderr)
    sys.exit(1)

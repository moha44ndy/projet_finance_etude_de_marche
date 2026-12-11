# -*- coding: utf-8 -*-
"""Build clean PDF livrable v1.5 (rapport + annexes B + A)."""
import csv
import markdown
import pathlib
import shutil
import subprocess
import sys

base = pathlib.Path(__file__).resolve().parent
reg = base.parent / "04_REGISTRE_DES_SOURCES" / "registre_sources.csv"
out_html = base / "Rapport_Djamo_Sumeria_v1.5.html"
out_pdf = base / "Rapport_Djamo_Sumeria_v1.5.pdf"


def clean(text, limit=None):
    s = (text or "").replace("|", "/").replace("\n", " ").replace("\r", " ").strip()
    # drop replacement chars from bad encodings
    s = s.replace("\ufffd", "'")
    if limit and len(s) > limit:
        return s[: limit - 1].rstrip() + "…"
    return s


def rebuild_annexe_a():
    shutil.copy2(reg, base / "registre_sources.csv")
    with reg.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    lines = [
        "# Annexe A — Registre des sources",
        "",
        "Sources publiques utilisées dans le rapport (SRC-001 → SRC-%03d). "
        "Les URL sont données en clair ; les champs longs sont tronqués pour la lisibilité PDF, "
        "sans altérer l’identifiant ni le statut." % len(rows),
        "",
        "| ID | Entreprise | Thème | Information extraite | Source | URL | Date doc. | Consultation | Fiabilité | Statut | Notes |",
        "|----|------------|-------|----------------------|--------|-----|-----------|--------------|-----------|--------|-------|",
    ]
    for r in rows:
        lines.append(
            "| "
            + " | ".join(
                [
                    clean(r.get("ID"), 12),
                    clean(r.get("Entreprise"), 28),
                    clean(r.get("Theme"), 28),
                    clean(r.get("Information_extraite"), 220),
                    clean(r.get("Source"), 70),
                    clean(r.get("URL"), 90),
                    clean(r.get("Date_document"), 28),
                    clean(r.get("Consultation"), 14),
                    clean(r.get("Fiabilite"), 28),
                    clean(r.get("Statut"), 36),
                    clean(r.get("Notes"), 100),
                ]
            )
            + " |"
        )
    out = base / "Annexe_A_Registre_des_sources.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(rows)


n_src = rebuild_annexe_a()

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
table { border-collapse: collapse; width: 100%; margin: 0.7em 0; font-size: 7.5pt; }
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
    <p>Étude indépendante collective — Livrable <strong>v1.5</strong></p>
    <p>11 décembre 2026</p>
  </div>
  <p class="note"><strong>Méthode.</strong> Sources publiques (annexe A, SRC-001 à SRC-%03d).
  Trois niveaux : capacité · valeur proposée · impact mesuré (ce dernier non établi).
  Absences documentées en <strong>annexe B</strong>.
  Hypothèse : partiellement confirmée, clause par clause.</p>
</div>
""" % n_src

doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<title>Rapport Djamo × Sumeria — v1.5</title>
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
print("SRC rows:", n_src)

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

# -*- coding: utf-8 -*-
"""Build clean PDF livrable v1.5 (rapport + annexes B + A)."""
import csv
import markdown
import pathlib
import subprocess
import sys

base = pathlib.Path(__file__).resolve().parent
reg = base.parent / "04_REGISTRE_DES_SOURCES" / "registre_sources.csv"
out_html = base / "Rapport_Djamo_Sumeria_v2.2.html"
out_pdf = base / "Rapport_Djamo_Sumeria_v2.2.pdf"


def clean(text, limit=None):
    s = (text or "").replace("|", "/").replace("\n", " ").replace("\r", " ").strip()
    # drop replacement chars from bad encodings
    s = s.replace("\ufffd", "'").replace("\u2014", "-")
    if limit and len(s) > limit:
        return s[: limit - 1].rstrip() + "…"
    return s


def rebuild_annexe_a():
    with reg.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    public = [r for r in rows if r.get("ID", "").strip() not in ("SRC-066", "SRC-067")]
    traces = [r for r in rows if r.get("ID", "").strip() in ("SRC-066", "SRC-067")]

    def url_cell(url: str) -> str:
        u = (url or "").strip()
        if not u:
            return "(non renseignée)"
        if u.startswith("(") or u.startswith("http"):
            # full URL in A.1 when short; else pointer to A.3
            if u.startswith("http") and len(u) > 90:
                return "voir A.3"
            return clean(u)
        return clean(u)

    lines = [
        "# Annexe A - Registre des sources",
        "",
        "Index du rapport au **11/12/2026**. Les **sources publiques** vont de **SRC-001 à SRC-065**. "
        "**SRC-066** et **SRC-067** sont des **journaux de recherche internes** (traces internes), "
        "et non des sources publiques indépendantes.",
        "",
        "## Principes éditoriaux",
        "",
        "Le registre distingue **fiabilité** (qui publie) et **statut de vérification** "
        "(usage autorisé dans le rapport). Ces deux colonnes ne se confondent pas.",
        "",
        "**Statuts uniformisés :** `Vérifié` · `Vérifié (déclaratif)` · `À recouper` · "
        "`Écarté comme fait` · `Trace interne`.",
        "",
        "**Dates.** Formats préférentiels **JJ/MM/AAAA**. Distinguer, quand c’est pertinent : "
        "date de publication, date d’entrée en vigueur, période concernée, date de consultation "
        "(consultation figée au **11/12/2026**).",
        "",
        "- Une source officielle établit uniquement ce qu’elle contient effectivement.",
        "- Une déclaration d’entreprise reste déclarative.",
        "- Un article de presse ne remplace pas la lecture des comptes.",
        "- Un avis BALO ≠ consultation des états financiers détaillés.",
        "- « Non trouvé dans les recherches effectuées » ≠ « l’information n’existe pas ».",
        "",
        "**Écartées comme fait.** SRC-032 (GetLatka) : estimation tierce, exclue des "
        "comparaisons financières. SRC-053 (Meridien) : usage limité à la correction "
        "d’erreurs de brouillon.",
        "",
        "**Chevauchements documentaires (ne pas compter comme confirmations indépendantes) :** "
        "SRC-005 / SRC-011 / SRC-058 (mentions légales / API Sumeria) ; "
        "SRC-033 / SRC-063 (même URL Pappers, avis de publication).",
        "",
        "**Gaps.** G-F01, G-R04, G-R05, G-R10, G-F05 - `Matrice_gaps_documentaires.md`.",
        "",
        "## A.1 Sources publiques (SRC-001 → SRC-065)",
        "",
        "Les URL longues sont renvoyées à l’**index A.3** (URL complètes, sans troncature).",
        "",
        "| ID | Entreprise | Thème | Information effectivement établie | Source | URL | Date doc. | Consultation | Fiabilité | Statut | Notes |",
        "|----|------------|-------|-----------------------------------|--------|-----|-----------|--------------|-----------|--------|-------|",
    ]
    for r in public:
        lines.append(
            "| "
            + " | ".join(
                [
                    clean(r.get("ID"), 12),
                    clean(r.get("Entreprise"), 40),
                    clean(r.get("Theme"), 48),
                    clean(r.get("Information_extraite"), 420),
                    clean(r.get("Source"), 100),
                    url_cell(r.get("URL")),
                    clean(r.get("Date_document"), 48),
                    clean(r.get("Consultation"), 14),
                    clean(r.get("Fiabilite"), 48),
                    clean(r.get("Statut"), 28),
                    clean(r.get("Notes"), 220),
                ]
            )
            + " |"
        )

    lines += [
        "",
        "## A.2 Journaux de recherche internes (SRC-066 → SRC-067)",
        "",
        "Ces entrées sont des **traces internes** : elles documentent les recherches "
        "des auteurs. Elles ne prouvent ni l’inexistence des comptes Lydia, ni "
        "l’inexistence d’un CA Djamo ; elles établissent seulement que ces éléments "
        "**n’ont pas été obtenus ou identifiés** dans les recherches effectuées au 11/12/2026. "
        "Pour SRC-067 : GetLatka et LinkedIn **ne constituent pas** des preuves officielles "
        "du chiffre d’affaires de Djamo.",
        "",
        "| ID | Objet | Contenu de la vérification | Pistes consultées | Date | Fiabilité | Statut | Notes |",
        "|----|-------|----------------------------|-------------------|------|-----------|--------|-------|",
    ]
    for r in traces:
        lines.append(
            "| "
            + " | ".join(
                [
                    clean(r.get("ID"), 12),
                    clean(r.get("Theme"), 60),
                    clean(r.get("Information_extraite"), 420),
                    clean(r.get("Source"), 100),
                    clean(r.get("Consultation") or r.get("Date_document"), 14),
                    clean(r.get("Fiabilite"), 60),
                    clean(r.get("Statut"), 28),
                    clean(r.get("Notes"), 200),
                ]
            )
            + " |"
        )

    lines += [
        "",
        "## A.3 Index des URL complètes (sources publiques)",
        "",
        "URL non tronquées. Les références **sans URL publique identifiée** "
        "(SRC-056, SRC-057) restent des références documentaires archivées localement. "
        "Références partageant la même URL : **SRC-005 / SRC-011 / SRC-058** ; "
        "**SRC-033 / SRC-063**.",
        "",
        "| ID | URL complète ou statut documentaire |",
        "|----|-------------------------------------|",
    ]
    for r in public:
        rid = clean(r.get("ID"), 12)
        url = (r.get("URL") or "").strip()
        if not url:
            lines.append(f"| {rid} | (non renseignée) |")
        else:
            lines.append(f"| {rid} | {clean(url)} |")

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

def rewrite_img_srcs(html: str) -> str:
    """Point markdown-relative figures/… to absolute file URIs for Chrome PDF."""
    import re

    def repl(m):
        rel = m.group(1).replace("\\", "/")
        abs_path = (base / rel).resolve()
        return f'src="{abs_path.as_uri()}"'

    return re.sub(r'src="(figures/[^"]+)"', repl, html)


def compact_md_tables(text: str) -> str:
    """Markdown tables break if blank lines sit between rows."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("|"):
            block = [line]
            j = i + 1
            while j < len(lines):
                nxt = lines[j]
                if nxt.lstrip().startswith("|"):
                    block.append(nxt)
                    j += 1
                    continue
                if nxt.strip() == "":
                    k = j + 1
                    while k < len(lines) and lines[k].strip() == "":
                        k += 1
                    if k < len(lines) and lines[k].lstrip().startswith("|"):
                        j = k
                        continue
                break
            out.extend(block)
            i = j
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


parts = []
for f in files:
    text = compact_md_tables((base / f).read_text(encoding="utf-8"))
    body = markdown.markdown(
        text, extensions=["tables", "fenced_code", "sane_lists"]
    )
    body = rewrite_img_srcs(body)
    parts.append(f'<section class="chapter">{body}</section>')

css = """
:root {
  --ink: #142033;
  --text: #1c2430;
  --muted: #5c6b7a;
  --line: #d8e0e8;
  --soft: #f4f7fa;
  --navy: #0b2f47;
  --navy-2: #164866;
  --accent: #b08d57;
}
@page {
  size: A4;
  margin: 18mm 16mm 20mm 16mm;
  @bottom-left {
    content: "Djamo × Sumeria  ·  étude comparative";
    font-family: "Segoe UI", Calibri, sans-serif;
    font-size: 7.5pt;
    color: #7a8794;
  }
  @bottom-right {
    content: counter(page);
    font-family: "Segoe UI", Calibri, sans-serif;
    font-size: 8pt;
    color: #4a5866;
  }
}
@page :first {
  margin: 0;
  @bottom-left { content: none; }
  @bottom-right { content: none; }
}
html { font-size: 10.2pt; }
body {
  font-family: Cambria, "Times New Roman", Times, serif;
  color: var(--text);
  line-height: 1.48;
  text-rendering: optimizeLegibility;
}
h1, h2, h3, h4, .cover, .meta, th {
  font-family: "Segoe UI", Calibri, "Helvetica Neue", Arial, sans-serif;
}
h1 {
  font-size: 15.5pt;
  font-weight: 600;
  color: var(--navy);
  letter-spacing: -0.01em;
  border-bottom: 1.5px solid var(--navy);
  padding-bottom: 7px;
  margin: 0 0 0.85em 0;
}
h2 {
  font-size: 11.5pt;
  font-weight: 600;
  color: var(--navy-2);
  margin: 1.35em 0 0.45em 0;
  padding-bottom: 3px;
  border-bottom: 0.6px solid var(--line);
}
h3 {
  font-size: 10.5pt;
  font-weight: 600;
  color: var(--navy-2);
  margin: 1.05em 0 0.35em 0;
}
p { margin: 0.45em 0; orphans: 3; widows: 3; }
ul, ol { margin: 0.4em 0 0.7em 1.15em; padding: 0; }
li { margin: 0.18em 0; }
strong { font-weight: 600; color: var(--ink); }
a { color: var(--navy-2); text-decoration: none; }
blockquote {
  border-left: 2.5px solid var(--accent);
  margin: 0.9em 0;
  padding: 0.55em 0.85em;
  background: var(--soft);
  color: #2a3642;
  font-size: 0.97em;
}
table {
  border-collapse: collapse;
  width: 100%;
  margin: 0.85em 0 1.1em 0;
  font-size: 7.6pt;
  font-family: "Segoe UI", Calibri, Arial, sans-serif;
  line-height: 1.28;
}
th, td {
  border: 0.6px solid #c9d3dd;
  padding: 4.5px 6px;
  vertical-align: top;
  overflow-wrap: anywhere;
  word-break: normal;
  hyphens: manual;
}
th {
  background: var(--navy);
  color: #fff;
  text-align: left;
  font-weight: 600;
  letter-spacing: 0.01em;
  white-space: normal;
}
tr:nth-child(even) td { background: #f7fafc; }
code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 8.2pt;
  background: #eef2f6;
  padding: 0.05em 0.28em;
  border-radius: 2px;
}
pre {
  font-size: 7.6pt;
  background: var(--soft);
  border: 0.6px solid var(--line);
  padding: 8px 10px;
  white-space: pre-wrap;
}
img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 1em auto 0.35em auto;
  border: none;
  border-radius: 2px;
}
.figcap {
  font-family: "Segoe UI", Calibri, sans-serif;
  font-size: 8pt;
  color: var(--muted);
  text-align: center;
  margin: 0 0 1.1em 0;
}
section.chapter {
  page-break-before: always;
}
section.chapter:first-of-type {
  page-break-before: avoid;
}
section.chapter > h1:first-child {
  margin-top: 0;
}

/* Cover */
.cover {
  page-break-after: always;
  break-after: page;
  box-sizing: border-box;
  background: #fff;
}
.cover-hero {
  background: linear-gradient(160deg, #0b2f47 0%, #123a56 55%, #0e334c 100%);
  color: #fff;
  padding: 24mm 16mm 16mm 16mm;
  position: relative;
  box-sizing: border-box;
}
.cover-hero::after {
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: 0;
  height: 3px;
  background: var(--accent);
}
.cover-eyebrow {
  font-family: "Segoe UI", Calibri, sans-serif;
  font-size: 8.5pt;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #b7c9d6;
  margin: 0 0 14px 0;
}
.cover-hero h1 {
  border: none;
  color: #fff;
  font-size: 26pt;
  font-weight: 600;
  line-height: 1.15;
  margin: 0 0 12px 0;
  letter-spacing: -0.02em;
  padding: 0;
}
.cover-hero .sub {
  font-family: "Segoe UI", Calibri, sans-serif;
  font-size: 11pt;
  line-height: 1.45;
  color: #d5e3ec;
  margin: 0;
  max-width: 150mm;
  font-weight: 400;
}
.cover-body {
  padding: 10mm 16mm 6mm 16mm;
}
.cover-meta {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px 16px;
  font-family: "Segoe UI", Calibri, sans-serif;
  font-size: 9.5pt;
  line-height: 1.4;
  margin: 0 0 8mm 0;
}
.cover-meta .label {
  display: block;
  font-size: 7.5pt;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 3px;
}
.cover-meta .value {
  color: var(--ink);
  font-weight: 600;
}
.cover-meta .value span.role {
  display: block;
  font-weight: 400;
  color: var(--muted);
  font-size: 8.8pt;
  margin-top: 1px;
}
.cover-rule {
  height: 1px;
  background: var(--line);
  margin: 0 0 8mm 0;
}
.cover-note {
  font-family: "Segoe UI", Calibri, sans-serif;
  font-size: 8.4pt;
  line-height: 1.45;
  color: #3d4b58;
  background: var(--soft);
  border: 0.6px solid var(--line);
  border-left: 2.5px solid var(--accent);
  padding: 10px 12px;
}
.cover-note strong { color: var(--navy); }
.cover-foot {
  margin: 18mm 16mm 12mm 16mm;
  padding-top: 5mm;
  font-family: "Segoe UI", Calibri, sans-serif;
  font-size: 8pt;
  color: var(--muted);
  display: flex;
  justify-content: space-between;
  gap: 12px;
  border-top: 0.6px solid var(--line);
}
h2, h3 { page-break-after: avoid; break-after: avoid; }
h2 + p, h2 + ul, h2 + ol, h2 + blockquote, h2 + table,
h3 + p, h3 + ul, h3 + ol, h3 + blockquote, h3 + table {
  page-break-before: avoid;
  break-before: avoid;
}
table { page-break-inside: auto; }
tr { page-break-inside: avoid; }
img { page-break-inside: avoid; }
"""

cover = """
<div class="cover">
  <div class="cover-hero">
    <p class="cover-eyebrow">Étude comparative indépendante</p>
    <h1>Djamo × Sumeria</h1>
    <p class="sub">Contribution de l’innovation technologique à la création de valeur
    dans deux environnements réglementaires</p>
  </div>
  <div class="cover-body">
    <div class="cover-meta">
      <div>
        <span class="label">Auteur</span>
        <div class="value">Mohamed Ndiaye<span class="role">Finance, business, technologie</span></div>
      </div>
      <div>
        <span class="label">Auteur</span>
        <div class="value">Samuel Ouattara<span class="role">Stratégie, réglementation, environnement</span></div>
      </div>
      <div>
        <span class="label">Formation</span>
        <div class="value">ECE Paris · Bachelor Informatique<br>
        <span class="role">(Administrateur d'infrastructure réseau et système)</span></div>
      </div>
      <div>
        <span class="label">Livrable</span>
        <div class="value">v2.2 · 11 décembre 2026<span class="role">Sources figées à cette date</span></div>
      </div>
    </div>
    <div class="cover-rule"></div>
    <div class="cover-note">
      <strong>Méthode.</strong> Sources publiques SRC-001 à SRC-065 (annexe A) ;
      traces internes SRC-066/067 (non sources publiques).
      Trois niveaux d’analyse : capacité, valeur proposée, impact mesuré (non établi).
      Hypothèse : partiellement confirmée, clause par clause.
    </div>
  </div>
  <div class="cover-foot">
    <span>Document indépendant · hors ECE Finance Club</span>
    <span>Usage analytique et académique</span>
  </div>
</div>
"""

doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<title>Rapport Djamo x Sumeria - v2.2</title>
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
    try:
        out_html.unlink(missing_ok=True)
    except OSError:
        pass
else:
    print("PDF MISSING", file=sys.stderr)
    sys.exit(1)

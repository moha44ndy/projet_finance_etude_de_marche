# -*- coding: utf-8 -*-
"""Generate illustrative diagrams for the Djamo x Sumeria report (academic style)."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patches as mpatches

OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)

# Palette (not purple-on-white AI default): deep teal + sand + charcoal
TEAL = "#0B3D5C"
TEAL2 = "#1A6B8A"
SAND = "#E8F1F6"
ACCENT = "#C45C26"
INK = "#1A1A1A"
MUTED = "#5A6A75"
OK = "#2F6F4E"
WARN = "#8A6A1F"
BAD = "#8B3A3A"


def _base(w=10, h=4.2):
    fig, ax = plt.subplots(figsize=(w, h), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.2)
    ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    return fig, ax


def _box(ax, x, y, w, h, text, fc=SAND, ec=TEAL, fs=9, tw=None):
    p = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=1.4,
        edgecolor=ec,
        facecolor=fc,
    )
    ax.add_patch(p)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fs,
        color=INK,
        fontweight="medium",
        wrap=True,
        linespacing=1.25,
    )


def _arrow(ax, x1, y1, x2, y2):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6),
    )


def fig_chaine():
    fig, ax = _base(10, 3.6)
    ax.set_ylim(0, 3.6)
    ax.text(5, 3.25, "Chaîne analytique de l'étude", ha="center", fontsize=13, color=TEAL, fontweight="bold")
    items = [
        (0.35, "Environnement\néconomique &\nréglementaire"),
        (2.7, "Innovation\ntechnologique"),
        (5.05, "Modèle\néconomique"),
        (7.4, "Création\nde valeur"),
    ]
    for x, t in items:
        _box(ax, x, 0.9, 2.0, 1.7, t, fs=9)
    for i in range(3):
        _arrow(ax, items[i][0] + 2.0, 1.75, items[i + 1][0], 1.75)
    ax.text(
        5,
        0.35,
        "Impact économique mesuré : non établi avec les sources publiques (annexe B)",
        ha="center",
        fontsize=8,
        color=MUTED,
        style="italic",
    )
    fig.savefig(OUT / "01_chaine_analytique.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_entites_djamo():
    fig, ax = _base(10, 4.5)
    ax.set_ylim(0, 4.5)
    ax.text(5, 4.15, "Djamo - architecture multi-entités", ha="center", fontsize=13, color=TEAL, fontweight="bold")
    _box(ax, 3.2, 3.2, 3.6, 0.7, "Marque / application Djamo", fc="#F4F7F9", fs=10)
    _box(ax, 0.3, 1.4, 2.9, 1.3, "Djamo CI SA\nEP.CI.005/2025\nCompte · carte · ponts MM", fc=SAND, fs=8.5)
    _box(ax, 3.55, 1.4, 2.9, 1.3, "Djamo Finances SA\nSFD A-1-1/25-1\nCrédit · épargne", fc="#F7F0E8", ec=ACCENT, fs=8.5)
    _box(ax, 6.8, 1.4, 2.9, 1.3, "Djamo Invest SAS\nAA/2023-04\nMise en relation", fc="#EEF4F0", ec=OK, fs=8.5)
    _arrow(ax, 5, 3.2, 1.75, 2.7)
    _arrow(ax, 5, 3.2, 5, 2.7)
    _arrow(ax, 5, 3.2, 8.25, 2.7)
    ax.text(5, 0.55, "Les autorisations d'une entité ne se transfèrent pas automatiquement à la marque.", ha="center", fontsize=8, color=MUTED)
    ax.text(5, 0.2, "Cartes / ME : Djamo = distributeur ; émetteur = partenaire (écart BGFI/Ecobank CI documenté)", ha="center", fontsize=7.5, color=MUTED)
    fig.savefig(OUT / "02_entites_djamo.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_entites_sumeria():
    fig, ax = _base(10, 4.2)
    ax.text(5, 3.85, "Sumeria / Lydia Solutions - une EME, deux marques", ha="center", fontsize=12, color=TEAL, fontweight="bold")
    _box(ax, 2.5, 2.7, 5.0, 0.85, "Lydia Solutions SAS\nEME ACPR · CIB 17598 · REGAFI 62677", fc=SAND, fs=9.5)
    _box(ax, 0.6, 0.7, 4.0, 1.3, "Marque Lydia\nP2P / historique\nPérimètre distinct", fc="#F4F7F9", fs=9)
    _box(ax, 5.4, 0.7, 4.0, 1.3, "Marque Sumeria\nCompte quotidien · IBAN · cartes\nUpsell / prime commerciale", fc="#F7F0E8", ec=ACCENT, fs=9)
    _arrow(ax, 4.0, 2.7, 2.6, 2.0)
    _arrow(ax, 6.0, 2.7, 7.4, 2.0)
    ax.text(5, 0.25, "Ne pas fusionner les périmètres d'activité des deux marques.", ha="center", fontsize=8, color=MUTED)
    fig.savefig(OUT / "03_entites_sumeria.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_niveaux():
    fig, ax = _base(10, 3.8)
    ax.set_ylim(0, 3.8)
    ax.text(5, 3.45, "Trois niveaux d'analyse technologique", ha="center", fontsize=13, color=TEAL, fontweight="bold")
    levels = [
        (0.4, "1. Capacité", "Fonctionnalité\ndocumentée\n(confirmée / déclarée)", SAND, TEAL, "Documenté"),
        (3.5, "2. Valeur proposée", "Ce que la capacité\npeut faciliter\n(accès, UX, capture)", "#F7F0E8", ACCENT, "Plausible"),
        (6.6, "3. Impact mesuré", "Effet sur coûts,\nrétention, rentabilité", "#F6EAEA", BAD, "Non établi"),
    ]
    for x, title, body, fc, ec, tag in levels:
        _box(ax, x, 0.85, 2.9, 2.1, f"{title}\n\n{body}", fc=fc, ec=ec, fs=8.5)
        ax.text(x + 1.45, 0.45, tag, ha="center", fontsize=8, color=ec, fontweight="bold")
    fig.savefig(OUT / "04_niveaux_preuve.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_freemium():
    fig, ax = _base(10, 4.0)
    ax.text(5, 3.65, "Famille freemium - mécanismes distincts", ha="center", fontsize=12, color=TEAL, fontweight="bold")
    _box(ax, 0.4, 1.5, 4.4, 1.8, "Djamo CI (EP)\n\nFree → Premium 2 000 FCFA\n+ commissions ponts Mobile Money\n(+ SFD/AA : poids NC)", fc=SAND, fs=9)
    _box(ax, 5.2, 1.5, 4.4, 1.8, "Sumeria\n\nBasique 0 € → cartes / packs\n+ prime commerciale conditionnée\n(≠ intérêt bancaire / livret)", fc="#F7F0E8", ec=ACCENT, fs=9)
    ax.text(5, 0.7, "Même famille de modèle ≠ équivalence économique des mécanismes", ha="center", fontsize=9, color=MUTED, style="italic")
    ax.text(5, 0.3, "Un service proposé n'implique pas des revenus significatifs démontrés", ha="center", fontsize=8, color=MUTED)
    fig.savefig(OUT / "05_freemium_mecanismes.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_finance():
    fig, ax = _base(10, 4.0)
    ax.text(5, 3.65, "Asymétrie d'information financière", ha="center", fontsize=12, color=TEAL, fontweight="bold")
    _box(ax, 0.4, 1.35, 4.4, 1.9, "Djamo\n\nCA : non communiqué\nMécanismes CGU documentés\nLevées ~30 M$ (presse)\nGetLatka : écarté", fc=SAND, fs=9)
    _box(ax, 5.2, 1.35, 4.4, 1.9, "Lydia Solutions\n\nPNB / pertes : presse\nAvis BALO ≠ comptes lus\nCash-flow 2026 : claim ≠ RN 2025\nMix Lydia/Sumeria : NC", fc="#F7F0E8", ec=ACCENT, fs=9)
    ax.text(5, 0.55, "Interdit : duel CA Djamo ↔ PNB Lydia · levées = revenus · cash-flow = rentabilité nette", ha="center", fontsize=8, color=BAD)
    fig.savefig(OUT / "06_asymetrie_finance.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_comparaison():
    fig, ax = _base(10, 4.6)
    ax.set_ylim(0, 4.6)
    ax.text(5, 4.25, "Lecture comparative (sans gagnant artificiel)", ha="center", fontsize=12, color=TEAL, fontweight="bold")
    rows = [
        ("Marché", "Inclusion · Mobile Money", "Compte digital saturé"),
        ("Statut", "EP (+ SFD + AA)", "EME"),
        ("ME / carte", "Distributeur + partenaires", "Émission internalisée"),
        ("Valeur client", "Accès / interopérabilité", "Expérience de compte"),
        ("Preuve finance", "Signaux déclaratifs", "PNB presse + avis BALO"),
    ]
    ax.text(2.2, 3.7, "Djamo", ha="center", fontsize=10, color=TEAL, fontweight="bold")
    ax.text(7.5, 3.7, "Sumeria / Lydia", ha="center", fontsize=10, color=ACCENT, fontweight="bold")
    y = 3.2
    for label, a, b in rows:
        ax.text(0.25, y + 0.15, label, fontsize=8, color=MUTED, fontweight="bold")
        _box(ax, 1.1, y, 3.3, 0.45, a, fc=SAND, fs=7.5)
        _box(ax, 5.6, y, 3.9, 0.45, b, fc="#F7F0E8", ec=ACCENT, fs=7.5)
        y -= 0.55
    ax.text(5, 0.25, "La régulation influence les choix ; elle n'explique pas seule les écarts de modèle.", ha="center", fontsize=8, color=MUTED)
    fig.savefig(OUT / "07_comparaison.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_cover_banner():
    fig, ax = plt.subplots(figsize=(10, 2.2), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.2)
    ax.axis("off")
    fig.patch.set_facecolor(TEAL)
    ax.set_facecolor(TEAL)
    ax.text(5, 1.35, "Djamo  ×  Sumeria", ha="center", fontsize=18, color="white", fontweight="bold")
    ax.text(
        5,
        0.7,
        "Innovation technologique · modèles économiques · création de valeur\ndans deux environnements réglementaires",
        ha="center",
        fontsize=9,
        color="#D7E6EE",
        linespacing=1.4,
    )
    fig.savefig(OUT / "00_bandeau.png", bbox_inches="tight", facecolor=TEAL)
    plt.close(fig)


if __name__ == "__main__":
    fig_cover_banner()
    fig_chaine()
    fig_entites_djamo()
    fig_entites_sumeria()
    fig_niveaux()
    fig_freemium()
    fig_finance()
    fig_comparaison()
    print("OK", list(OUT.glob("*.png")))

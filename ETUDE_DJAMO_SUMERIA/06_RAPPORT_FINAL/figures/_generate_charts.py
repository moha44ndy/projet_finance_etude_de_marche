# -*- coding: utf-8 -*-
"""Charts from public/qualified series for the Djamo x Sumeria report."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
TEAL = "#0B3D5C"
ACCENT = "#C45C26"
MUTED = "#5A6A75"
OK = "#2F6F4E"
LOSS = "#8B3A3A"


def _style(ax, title, footnote):
    ax.set_title(title, color=TEAL, fontsize=12, fontweight="bold", pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#B0BEC5")
    ax.spines["bottom"].set_color("#B0BEC5")
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.grid(axis="y", color="#E6EEF2", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.figure.text(0.5, 0.02, footnote, ha="center", fontsize=7, color=MUTED, style="italic")


def chart_lydia_pnb_perte():
    years = ["2024", "2025"]
    pnb = [22.6, 25.0]
    perte = [19.3, 13.0]
    x = np.arange(len(years))
    w = 0.34

    fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=160)
    b1 = ax.bar(x - w / 2, pnb, w, label="PNB (M€)", color=TEAL)
    b2 = ax.bar(x + w / 2, perte, w, label="Perte nette (M€)", color=LOSS, alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels(years)
    ax.set_ylabel("Millions d'euros", color=MUTED, fontsize=9)
    ax.legend(frameon=False, fontsize=8)
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.4, f"{h:g}", ha="center", va="bottom", fontsize=8, color="#222")
    _style(
        ax,
        "Lydia Solutions - PNB et perte nette (2024–2025)",
        "Source : presse (SRC-019 ; SRC-064). Fascicules comptables non lus. Ne pas assimiler à un CA Djamo.",
    )
    fig.tight_layout(rect=[0, 0.06, 1, 1])
    fig.savefig(OUT / "08_lydia_pnb_perte.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def chart_lydia_trajectoire():
    """Simple line: PNB up, loss down - with claim 2026 as separate marker note."""
    years = [2024, 2025]
    pnb = [22.6, 25.0]
    perte = [19.3, 13.0]

    fig, ax1 = plt.subplots(figsize=(8.2, 4.2), dpi=160)
    ax2 = ax1.twinx()
    l1 = ax1.plot(years, pnb, "o-", color=TEAL, lw=2.2, markersize=7, label="PNB (M€)")
    l2 = ax2.plot(years, perte, "s--", color=LOSS, lw=2.0, markersize=7, label="Perte nette (M€)")
    ax1.set_xticks(years)
    ax1.set_xlabel("Exercice", color=MUTED, fontsize=9)
    ax1.set_ylabel("PNB (M€)", color=TEAL, fontsize=9)
    ax2.set_ylabel("Perte nette (M€)", color=LOSS, fontsize=9)
    ax1.set_ylim(0, 30)
    ax2.set_ylim(0, 30)
    lines = l1 + l2
    ax1.legend(lines, [l.get_label() for l in lines], frameon=False, fontsize=8, loc="upper left")
    ax1.annotate(
        "Claim 2026 (presse) : cash « structurel »\n≠ résultat net 2025",
        xy=(2025, 25),
        xytext=(2024.15, 8),
        fontsize=7.5,
        color=ACCENT,
        arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1),
    )
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)
    ax1.grid(axis="y", color="#E6EEF2", linewidth=0.8)
    ax1.set_title(
        "Trajectoire Lydia Solutions - agrégats presse",
        color=TEAL,
        fontsize=12,
        fontweight="bold",
        pad=10,
    )
    fig.text(
        0.5,
        0.02,
        "SRC-019 ; SRC-064 (presse). Claim cash-flow 2026 distinct du résultat 2025. Mix Lydia/Sumeria non publié.",
        ha="center",
        fontsize=7,
        color=MUTED,
        style="italic",
    )
    fig.tight_layout(rect=[0, 0.06, 1, 1])
    fig.savefig(OUT / "09_lydia_trajectoire.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def chart_levees_lydia():
    """Fundraising rounds from SRC-023 list (>227 M€ sum) - secondary aggregator."""
    # Tours listés SRC-023 (M€) - secondaire, à présenter comme fourchette
    labels = ["2013*", "seed+", "A", "B", "C", "D", "E"]
    amounts = [0.6, 3.6, 7, 13, 40, 72, 91]
    # Approximate years from notes: keep ordinal
    fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=160)
    x = np.arange(len(amounts))
    bars = ax.bar(x, amounts, color=TEAL, width=0.65)
    ax.plot(x, np.cumsum(amounts), "o-", color=ACCENT, lw=2, markersize=5, label="Cumul (M€)")
    ax.set_xticks(x)
    ax.set_xticklabels([f"T{i+1}\n{a:g} M€" for i, a in enumerate(amounts)], fontsize=7.5)
    ax.set_ylabel("Montant du tour / cumul (M€)", color=MUTED, fontsize=9)
    ax.legend(frameon=False, fontsize=8)
    total = sum(amounts)
    ax.axhline(total, color=MUTED, lw=0.8, ls=":", alpha=0.7)
    ax.text(len(amounts) - 1, total + 4, f"Somme tours listés ≈ {total:g} M€", ha="right", fontsize=8, color=MUTED)
    ax.text(0.02, 0.92, "Fourchette presse/déclaratif globale : ~227–235 M€", transform=ax.transAxes, fontsize=8, color=ACCENT)
    for bar, a in zip(bars, amounts):
        ax.text(bar.get_x() + bar.get_width() / 2, a + 1.5, f"{a:g}", ha="center", fontsize=7, color="#333")
    _style(
        ax,
        "Lydia - tours de financement listés (agrégateur secondaire)",
        "SRC-023 (secondaire) ; croiser SRC-022 (~235 M€ déclaratif). Levées ≠ revenus d'exploitation.",
    )
    fig.tight_layout(rect=[0, 0.06, 1, 1])
    fig.savefig(OUT / "10_lydia_levees.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def chart_djamo_signaux():
    """Djamo: no CA curve - show qualitative signal board as bars of known declared metrics (not comparable)."""
    fig, ax = plt.subplots(figsize=(8.2, 4.0), dpi=160)
    # Only plot what we can: fundraising ~30M$, users ~1-1.5M as index - better show two separate axes carefully
    cats = ["Levées cumul.\n(~30 M$)", "Users déclarés\n(~1–1,5 M)", "Part Premium\n(~25 %)", "CA annuel"]
    vals = [30, 1.25, 25, 0]  # CA = 0 means NC visually
    colors = [TEAL, "#1A6B8A", ACCENT, "#CCCCCC"]
    bars = ax.bar(cats, [30, 25, 25, 5], color=colors, width=0.55)
    # Custom labels instead of misleading scale
    ax.set_ylim(0, 40)
    ax.set_ylabel("Ordre de grandeur (échelle indicative)", color=MUTED, fontsize=8)
    labels_txt = ["~30 M$", "~1–1,5 M\nutilisateurs", "~25 %", "NC\n(non communiqué)"]
    for bar, txt in zip(bars, labels_txt):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.2, txt, ha="center", va="bottom", fontsize=8, color="#222")
    ax.set_yticklabels([])
    ax.tick_params(axis="y", length=0)
    _style(
        ax,
        "Djamo - signaux publics (pas une courbe de performance)",
        "SRC-003/010/030/031 (déclaratif / presse). Aucune série de CA. GetLatka écarté. Non comparable au PNB Lydia.",
    )
    fig.tight_layout(rect=[0, 0.06, 1, 1])
    fig.savefig(OUT / "11_djamo_signaux.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def chart_sumeria_tarifs():
    """Documented monthly prices SRC-014 - bar chart of offers."""
    labels = ["Basique", "Standard", "Noire", "Sumeria+", "Pack+Std", "Pack+Noire"]
    prices = [0, 4.99, 10.99, 4.99, 7.99, 13.99]
    fig, ax = plt.subplots(figsize=(8.2, 4.0), dpi=160)
    bars = ax.bar(labels, prices, color=[TEAL if p > 0 else "#B0BEC5" for p in prices], width=0.6)
    ax.set_ylabel("€ / mois", color=MUTED, fontsize=9)
    for bar, p in zip(bars, prices):
        ax.text(bar.get_x() + bar.get_width() / 2, p + 0.25, f"{p:g} €", ha="center", fontsize=8)
    ax.set_ylim(0, 16)
    _style(
        ax,
        "Sumeria - grilles d'abonnement (SRC-014, 24/04/2026)",
        "Annexe tarifaire officielle. Ne pas mélanger avec la grille annoncée pour 01/02/2027 (SRC-015). Prix ≠ revenus réalisés.",
    )
    fig.tight_layout(rect=[0, 0.06, 1, 1])
    fig.savefig(OUT / "12_sumeria_tarifs.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    chart_lydia_pnb_perte()
    chart_lydia_trajectoire()
    chart_levees_lydia()
    chart_djamo_signaux()
    chart_sumeria_tarifs()
    print("charts OK", sorted(p.name for p in OUT.glob("08*.png")) + sorted(p.name for p in OUT.glob("1*.png")))

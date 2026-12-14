#!/usr/bin/env python3
"""Иллюстрации к ЭКГ-кейсу «Ангинозная боль на фоне БЛНПГ и правые грудные отведения».

    python postroit.py

Строит три схемы для публикации (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_sgarbossa_proportsiya.png — подъём ST против глубины зубца S
     с порогами 0,25, 0,20 и 5 мм и замерами наблюдения.
  2. ris2_proportsiya_v1_v6r.png — глубина S, подъём ST и отношение ST/|S|
     в V1, V2, V3R–V6R.
  3. ris3_sravnenie_kriteriev.png — чувствительность и специфичность критериев
     Сгарбосса (1996), Смита — Сгарбосса (2012, 2015, 2020) и BARCELONA (2020).
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.8,
    "axes.edgecolor": "#95a5a6",
    "axes.labelcolor": "#1c2833",
    "axes.titlesize": 9.8,
    "axes.titleweight": "bold",
    "axes.titlecolor": "#1c2833",
    "xtick.color": "#566573",
    "ytick.color": "#566573",
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})

TEMNYY = "#1c2833"
SINIY = "#2471a3"
GOLUBOY = "#5499c7"
SVETLO_SINIY = "#d6eaf8"
KRASNYY = "#a93226"
SVETLO_KRASNYY = "#fadbd8"
ORANZH = "#ca6f1e"
SVETLO_ORANZH = "#fdebd0"
ZELENYY = "#1e8449"
SVETLO_ZELENYY = "#d4efdf"
SERYY = "#7f8c8d"


def ris1_sgarbossa_proportsiya() -> None:
    """График ST vs |S| с порогами 0,25 и 0,20, абсолютным порогом 5 мм и точками случая."""
    fig, ax = plt.subplots(figsize=(7.8, 4.1))

    s_vals = np.linspace(0, 42, 200)
    st_porog = 0.25 * s_vals
    st_porog20 = 0.20 * s_vals

    ax.fill_between(s_vals, 0, st_porog20, color=SVETLO_ZELENYY, alpha=0.45, zorder=1)
    ax.fill_between(s_vals, st_porog20, st_porog, color=SVETLO_ORANZH, alpha=0.55, zorder=1)
    ax.fill_between(s_vals, st_porog, 14.0, color=SVETLO_KRASNYY, alpha=0.40, zorder=1)

    ax.plot(s_vals, st_porog, color=KRASNYY, lw=2.2, label="Порог модифицированного правила Смита — Сгарбосса: ST / |S| = 0,25", zorder=3)
    ax.plot(s_vals, st_porog20, color=ORANZH, lw=1.6, ls=":", label="Порог 0,20 (более чувствительный вариант)", zorder=3)
    ax.plot(s_vals, np.full_like(s_vals, 5.0), color=SERYY, lw=1.5, ls="--", label="Третий критерий Сгарбосса (1996): ST ≥ 5 мм", zorder=3)

    # Замеры наблюдения в пересчёте на 10 мм/мВ
    tochki = [
        (38.0, 8.0, "V1, рис. 1 и 2 (≈ 0,21)", (-15.0, 1.2), KRASNYY),
        (36.0, 10.0, "V2, рис. 1 (≈ 0,28)", (-14.0, 2.2), KRASNYY),
        (34.0, 6.5, "V2, рис. 2 (≈ 0,19)", (-5.0, -3.2), ORANZH),
        (25.0, 5.2, "V3R (≈ 0,21)", (-12.5, 2.6), ORANZH),
        (16.0, 3.2, "V4R (≈ 0,20)", (-10.0, 3.0), ORANZH),
        (11.5, 2.0, "III (≈ 0,17)", (1.5, -1.5), SINIY),
    ]
    for sx, sy, lbl, (dx, dy), col in tochki:
        ax.scatter([sx], [sy], s=58, color=col, edgecolor="white", lw=1.2, zorder=5)
        ax.annotate(lbl, xy=(sx, sy), xytext=(sx + dx, sy + dy),
                    fontsize=7.8, fontweight="bold", color=col,
                    arrowprops=dict(arrowstyle="->", color=col, lw=0.9), zorder=6)

    ax.text(1.0, 12.4, "Чрезмерная дискордантность (ST/|S| ≥ 0,25)", fontsize=8.0, fontweight="bold", color="#7b241c")
    ax.text(25.0, 0.45, "Ожидаемая дискордантность при БЛНПГ", fontsize=7.8, fontweight="bold", color=ZELENYY)

    ax.set_xlim(0, 42)
    ax.set_ylim(0, 13.5)
    ax.set_xlabel("Глубина зубца S (в пересчёте на 10 мм/мВ), мм")
    ax.set_ylabel("Подъём ST в точке J (10 мм/мВ), мм")
    ax.grid(True, color="#dfe4e6", lw=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.24), frameon=False, fontsize=7.8, ncol=1)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris1_sgarbossa_proportsiya.png"))
    plt.close(fig)


def ris2_proportsiya_v1_v6r() -> None:
    """Глубина S, подъём ST и отношение ST/|S| по V1, V2, V3R–V6R (рис. 2, пересчёт к 10 мм/мВ)."""
    otv = ["V1", "V2", "V3R", "V4R", "V5R", "V6R"]
    s_mm = [38.0, 34.0, 25.0, 16.0, 9.5, 7.0]
    st_mm = [8.0, 6.5, 5.2, 3.2, 0.6, 0.9]
    x = np.arange(len(otv))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.7), gridspec_kw={"width_ratios": [1.25, 1.0]})

    w = 0.38
    b1 = ax1.bar(x - w / 2, s_mm, width=w, color=SINIY, label="Глубина зубца S", zorder=3)
    b2 = ax1.bar(x + w / 2, st_mm, width=w, color=KRASNYY, label="Подъём ST в точке J", zorder=3)
    for b, v in list(zip(b1, s_mm)) + list(zip(b2, st_mm)):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.6, f"{v:.1f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=7.0, color=TEMNYY)
    ax1.set_xticks(x)
    ax1.set_xticklabels(otv, fontsize=8.3, fontweight="bold")
    ax1.set_ylim(0, 44)
    ax1.set_ylabel("мм (пересчёт к 10 мм/мВ)")
    ax1.grid(axis="y", color="#dfe4e6", lw=0.6, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper right", frameon=False, fontsize=7.8)
    ax1.set_title("А. Зубец S и подъём ST", fontsize=9.2, pad=6)

    otv2 = otv[:4]
    otn = [st / s for st, s in zip(st_mm[:4], s_mm[:4])]
    x2 = np.arange(len(otv2))
    ax2.axhline(0.25, color=KRASNYY, lw=1.8, zorder=2)
    ax2.axhline(0.20, color=ORANZH, lw=1.4, ls=":", zorder=2)
    ax2.text(3.45, 0.255, "0,25", fontsize=7.6, color=KRASNYY, ha="right", va="bottom")
    ax2.text(3.45, 0.195, "0,20", fontsize=7.6, color=ORANZH, ha="right", va="top")
    ax2.plot(x2, otn, color=TEMNYY, lw=1.2, marker="o", ms=5, zorder=4)
    for xi, v in zip(x2, otn):
        ax2.text(xi, v + 0.012, f"{v:.2f}".replace(".", ","), ha="center", va="bottom",
                 fontsize=7.8, fontweight="bold", color=TEMNYY)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(otv2, fontsize=8.3, fontweight="bold")
    ax2.set_xlim(-0.5, 3.5)
    ax2.set_ylim(0, 0.40)
    ax2.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.2f}".replace(".", ",")))
    ax2.set_ylabel("ST / |S|")
    ax2.grid(axis="y", color="#dfe4e6", lw=0.6, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.text(1.5, 0.05, "V5R–V6R: подъём ST < 1 мм,\nотношение не вычисляется",
             ha="center", va="center", fontsize=7.3, color=SERYY)
    ax2.set_title("Б. Отношение ST / |S|", fontsize=9.2, pad=6)

    fig.tight_layout(w_pad=1.2)
    fig.savefig(os.path.join(OUT_DIR, "ris2_proportsiya_v1_v6r.png"))
    plt.close(fig)


def ris3_sravnenie_kriteriev() -> None:
    """Чувствительность и специфичность правил диагностики при БЛНПГ."""
    metody = [
        "Сгарбосса ≥ 3 балла\n(деривация, 1996)",
        "Сгарбосса ≥ 3 балла\n(Meyers, 2015)",
        "Смит — Сгарбосса\n(деривация, 2012)",
        "Смит — Сгарбосса\n(Meyers, 2015)",
        "Смит — Сгарбосса\n(когорта Di Marco, 2020)",
        "BARCELONA\n(когорта Di Marco, 2020)",
    ]
    sens = [36, 49, 91, 80, 68, 93]
    spec = [96, 100, 90, 99, 94, 94]

    fig, ax = plt.subplots(figsize=(7.8, 3.9))
    y = np.arange(len(metody))[::-1]
    h = 0.34

    b1 = ax.barh(y + h / 2, sens, height=h, color=KRASNYY, label="Чувствительность, %", zorder=3)
    b2 = ax.barh(y - h / 2, spec, height=h, color=SINIY, label="Специфичность, %", zorder=3)
    for b in b1:
        ax.text(b.get_width() + 1.2, b.get_y() + b.get_height() / 2, f"{int(b.get_width())} %",
                va="center", ha="left", fontsize=7.8, fontweight="bold", color=KRASNYY)
    for b in b2:
        ax.text(b.get_width() + 1.2, b.get_y() + b.get_height() / 2, f"{int(b.get_width())} %",
                va="center", ha="left", fontsize=7.8, fontweight="bold", color=SINIY)

    ax.set_yticks(y)
    ax.set_yticklabels(metody, fontsize=7.8)
    ax.set_xlim(0, 112)
    ax.set_xlabel("Диагностический показатель, %")
    ax.grid(axis="x", color="#dfe4e6", lw=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, 1.12), frameon=False, fontsize=8.0, ncol=2)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris3_sravnenie_kriteriev.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_sgarbossa_proportsiya()
    ris2_proportsiya_v1_v6r()
    ris3_sravnenie_kriteriev()
    print("Построены 3 иллюстрации в", OUT_DIR)

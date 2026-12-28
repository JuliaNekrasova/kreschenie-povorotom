#!/usr/bin/env python3
"""Схема к материалу «Трудные дыхательные пути».

    python postroit.py

Последовательность планов A–D воспроизводит информационно-методическое
письмо ГБУЗ ССиНМП им. А. С. Пучкова № 1-14/4189 от 25.12.2026 (раздел 4).
"""

from __future__ import annotations

import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})

TEMNYY = "#1c2833"
SERYY = "#566573"
SINIY = "#2471a3"
KRASNYY = "#a93226"
ZELENYY = "#1e8449"
FON_SIN = "#e4eef6"
FON_ZEL = "#e8f5ec"
FON_KR = "#f6e7e5"

OUT = os.path.dirname(os.path.abspath(__file__))


def blok(ax, x, y, w, h, tekst, fon, kraj, zhirnyy=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                facecolor=fon, edgecolor=kraj, linewidth=1.1))
    ax.text(x + w / 2, y + h / 2, tekst, ha="center", va="center", fontsize=8.3,
            color=TEMNYY, linespacing=1.3, fontweight="bold" if zhirnyy else "normal")


def strelka(ax, x1, y1, x2, y2, podpis=None, cvet=SERYY):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=11,
                                 color=cvet, lw=1.1))
    if podpis:
        ax.text((x1 + x2) / 2 + 0.08, (y1 + y2) / 2, podpis, ha="left", va="center",
                fontsize=7.6, color=cvet)


def plany() -> None:
    fig, ax = plt.subplots(figsize=(8.3, 7.4))
    ax.set_xlim(0, 10)
    ax.set_ylim(1.0, 11.3)
    ax.axis("off")

    L, W, H = 0.1, 6.0, 1.25
    R, WR = 7.1, 2.8
    ys = [8.9, 6.4, 3.9, 1.4]
    plany_txt = [
        "План A — преоксигенация и ларингоскопия\n(вне медицинской организации — до двух попыток)",
        "План B — ларингеальная трубка или маска",
        "План C — вентиляция лицевой маской\nс надувной манжетой (с воздуховодом)",
        "План D — коникотомия",
    ]
    uspeh_txt = [
        "Трубка в трахее:\nкапнография, аускультация;\nглубина и фиксация",
        "Устройство\nустановлено: проверка\nположения и вентиляции",
        "Вентиляция\nэффективна: контроль\nаспирации, вызов помощи",
    ]
    for i, (y, t) in enumerate(zip(ys, plany_txt)):
        posledniy = i == 3
        blok(ax, L, y, W, H, t, FON_KR if posledniy else FON_SIN, KRASNYY if posledniy else SINIY, True)
        if i < 3:
            blok(ax, R, y, WR, H, uspeh_txt[i], FON_ZEL, ZELENYY)
            strelka(ax, L + W, y + H / 2, R, y + H / 2, cvet=ZELENYY)
            ax.text((L + W + R) / 2, y + H / 2 + 0.2, "успешно", ha="center", fontsize=7.0, color=ZELENYY)
            strelka(ax, L + W / 2, y, L + W / 2, ys[i + 1] + H, "неуспешно", cvet=KRASNYY)

    ax.text(L, 11.25, "Предикторы трудной интубации и недостаточный опыт интубации — план A пропускается:",
            fontsize=8.2, color=TEMNYY, fontweight="bold", va="top")
    ax.text(L, 10.9, "сразу ларингеальная трубка или маска (при отсутствии противопоказаний) либо коникотомия",
            fontsize=8.2, color=SERYY, va="top")

    fig.savefig(os.path.join(OUT, "plany_a_d.png"))
    plt.close(fig)


if __name__ == "__main__":
    plany()
    print("OK:", OUT)

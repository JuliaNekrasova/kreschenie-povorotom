#!/usr/bin/env python3
"""Иллюстрации к чек-листу «Подозрение на острый аппендицит».

    python postroit.py

Строит две схемы (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_tochki_i_polozheniya.png — точки Мак-Бурнея и Ланца; положения
     червеобразного отростка относительно слепой и восходящей ободочной кишки.
  2. ris2_diagnostika_i_proby.png — чувствительность и специфичность клинических
     признаков (Golledge 1996, Ashdown 2012, Menteş 2010, Ahn 2016).
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Arc

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.edgecolor": "#95a5a6",
    "axes.labelcolor": "#1c2833",
    "axes.titlesize": 9.6,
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
SVETLO_SINIY = "#d6eaf8"
KRASNYY = "#a93226"
SVETLO_KRASNYY = "#fadbd8"
ORANZH = "#ca6f1e"
SVETLO_ORANZH = "#fdebd0"
ZELENYY = "#1e8449"
SVETLO_ZELENYY = "#d4efdf"
SERYY = "#7f8c8d"


def ris1_tochki_i_polozheniya() -> None:
    """Панель А: точки Мак-Бурнея и Ланца. Панель Б: варианты положения отростка."""
    from matplotlib.patches import FancyBboxPatch
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.6), gridspec_kw={"width_ratios": [8.1, 6.8]})

    # === Панель А: передняя брюшная стенка, вид спереди (правая сторона пациента — слева) ===
    ax1.set_xlim(-4.7, 3.4)
    ax1.set_ylim(-3.6, 3.0)
    ax1.set_aspect("equal")
    ax1.axis("off")

    t = np.linspace(0, 1, 80)
    bok_x = -2.05 - 0.25 * np.sin(np.pi * t)
    bok_y = 2.5 - 3.6 * t
    ax1.plot(bok_x, bok_y, color=SERYY, lw=1.5)
    ax1.plot(-bok_x, bok_y, color=SERYY, lw=1.5)
    asis_r = (-1.85, -1.25)
    asis_l = (1.85, -1.25)
    ax1.plot([-2.05, asis_r[0]], [-1.1, asis_r[1]], color=SERYY, lw=1.5)
    ax1.plot([2.05, asis_l[0]], [-1.1, asis_l[1]], color=SERYY, lw=1.5)
    ax1.plot([asis_r[0], -0.35], [asis_r[1], -2.55], color=SERYY, lw=1.3)
    ax1.plot([asis_l[0], 0.35], [asis_l[1], -2.55], color=SERYY, lw=1.3)
    ax1.plot([-0.35, 0.35], [-2.55, -2.55], color=SERYY, lw=1.3)
    rx = np.linspace(0, 2.05, 60)
    ry = 2.35 - 0.48 * (rx ** 1.35)
    ax1.plot(-rx, ry, color="#566573", lw=1.5)
    ax1.plot(rx, ry, color="#566573", lw=1.5)
    ax1.plot([0, 0], [2.35, -2.55], color="#d5dbdb", lw=1.0, ls=":")

    pupok = (0.0, 0.15)
    ax1.scatter([pupok[0]], [pupok[1]], s=34, color=TEMNYY, zorder=5)
    ax1.text(0.2, 0.28, "Пупок", fontsize=7.6, color=TEMNYY)
    ax1.scatter([asis_r[0], asis_l[0]], [asis_r[1], asis_l[1]], s=32, color=SINIY, marker="D", zorder=5)
    ax1.text(asis_l[0] - 0.1, asis_l[1] + 0.25, "Передняя верхняя\nподвздошная ость", ha="right", va="bottom",
             fontsize=6.9, color=SINIY)

    ax1.plot([pupok[0], asis_r[0]], [pupok[1], asis_r[1]], color=KRASNYY, lw=1.2, ls="--", zorder=3)
    mb = (pupok[0] + 2 / 3 * (asis_r[0] - pupok[0]), pupok[1] + 2 / 3 * (asis_r[1] - pupok[1]))
    ax1.scatter([mb[0]], [mb[1]], s=60, color=KRASNYY, edgecolor="white", lw=1.2, zorder=6)
    ax1.annotate("Точка Мак-Бурнея:\nграница наружной\nи средней трети\nлинии пупок — ость",
                 xy=mb, xytext=(-4.65, -0.4), fontsize=7.0, fontweight="bold", color=KRASNYY,
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="#fdedec", edgecolor=KRASNYY, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.0), zorder=7)

    ax1.plot([asis_r[0], asis_l[0]], [asis_r[1], asis_l[1]], color=ORANZH, lw=1.2, ls="--", zorder=3)
    lanz = (asis_r[0] + (asis_l[0] - asis_r[0]) / 3.0, asis_r[1])
    ax1.scatter([lanz[0]], [lanz[1]], s=60, color=ORANZH, edgecolor="white", lw=1.2, zorder=6)
    ax1.annotate("Точка Ланца: граница правой и средней\nтрети межостистой линии",
                 xy=lanz, xytext=(0.0, -3.25), ha="center", fontsize=7.0, fontweight="bold", color=ORANZH,
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="#fef5e7", edgecolor=ORANZH, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=ORANZH, lw=1.0), zorder=7)

    ax1.text(-3.3, 2.65, "Правая сторона\nпациента", fontsize=7.2, color=SERYY, ha="center")
    ax1.text(2.4, 2.65, "Левая сторона\nпациента", fontsize=7.2, color=SERYY, ha="center")
    ax1.set_title("А. Ориентиры передней брюшной стенки", fontsize=9.2, pad=4)

    # === Панель Б: слепая и восходящая кишка, терминальный отдел подвздошной кишки ===
    ax2.set_xlim(-3.4, 3.4)
    ax2.set_ylim(-3.6, 3.0)
    ax2.set_aspect("equal")
    ax2.axis("off")

    lx = np.linspace(-3.3, -0.2, 50)
    ly = 2.7 - 0.35 * np.exp(-((lx + 1.6) / 1.2) ** 2)
    ax2.fill_between(lx, ly, 3.0, color="#f6ddcc", zorder=1)
    ax2.text(-2.9, 2.75, "Печень", fontsize=7.2, color="#a04000", zorder=2)
    ax2.add_patch(FancyBboxPatch((-1.85, -0.6), 1.1, 2.6, boxstyle="round,pad=0.02,rounding_size=0.5",
                                 facecolor=SVETLO_SINIY, edgecolor=SINIY, lw=1.4, zorder=3))
    ax2.add_patch(Ellipse((-1.3, -0.75), 1.5, 1.25, facecolor=SVETLO_SINIY, edgecolor=SINIY, lw=1.4, zorder=3))
    ax2.text(-2.0, 1.1, "Восходящая\nободочная\nкишка", ha="right", va="center", fontsize=6.8, color=SINIY, zorder=6)
    ax2.text(-1.3, -0.7, "Слепая\nкишка", ha="center", va="center", fontsize=7.2, fontweight="bold", color=SINIY, zorder=6)
    ix = np.linspace(-0.6, 2.9, 60)
    iy = -0.45 + 0.35 * np.sin((ix + 0.6) * 1.1)
    ax2.plot(ix, iy, color="#aed6f1", lw=9, solid_capstyle="round", zorder=2)
    ax2.plot(ix, iy, color=SINIY, lw=0.8, zorder=2)
    ax2.text(2.4, 0.15, "Подвздошная\nкишка", ha="center", fontsize=6.8, color=SINIY)

    osn = (-1.05, -1.3)

    def otrostok(xs, ys, col, ls="-"):
        ax2.plot(xs, ys, color=col, lw=4.2, ls=ls, solid_capstyle="round", dash_capstyle="round", zorder=5)

    otrostok([osn[0], -0.75, -0.55], [osn[1], -1.9, -2.35], ZELENYY)
    otrostok([osn[0], -0.3, 0.55], [osn[1], -2.0, -2.9], KRASNYY)
    otrostok([osn[0], -0.2, 0.55], [osn[1], -1.25, -1.15], "#7d3c98")
    otrostok([osn[0], -1.9, -2.55], [osn[1], -1.6, -1.45], "#566573")
    otrostok([osn[0], -1.25, -1.35], [osn[1], -0.2, 0.75], ORANZH, ls=(0, (1.4, 1.2)))
    otrostok([-1.35, -1.45, -1.55], [0.75, 1.7, 2.35], "#b9770e", ls=(0, (1.4, 1.2)))

    podpisi = [
        ("Нисходящее: точки\nМак-Бурнея и Ланца", (-0.55, -2.35), (-2.3, -2.85), ZELENYY),
        ("Тазовое: боль над лобком,\nдизурия, тенезмы", (0.55, -2.9), (1.95, -3.2), KRASNYY),
        ("Медиальное: вздутие,\nрвота, сходство с ОКН", (0.55, -1.15), (2.2, -1.85), "#7d3c98"),
        ("Латеральное:\nболь в правом фланге", (-2.55, -1.45), (-2.65, -0.1), "#566573"),
        ("Ретроцекальное (позади\nслепой кишки): мягкий живот,\nпоясница, псоас-симптом", (-1.3, 0.4), (1.25, 1.2), ORANZH),
        ("Подпечёночное:\nправое подреберье", (-1.5, 2.2), (1.05, 2.4), "#b9770e"),
    ]
    for txt, xy, xyt, col in podpisi:
        ax2.annotate(txt, xy=xy, xytext=xyt, ha="center", va="center", fontsize=6.7, color=TEMNYY,
                     bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=col, lw=0.9),
                     arrowprops=dict(arrowstyle="-", color=col, lw=0.8), zorder=7)

    ax2.set_title("Б. Положения червеобразного отростка", fontsize=9.2, pad=4)

    fig.tight_layout(w_pad=0.6)
    fig.savefig(os.path.join(OUT_DIR, "ris1_tochki_i_polozheniya.png"))
    plt.close(fig)


def ris2_diagnostika_i_proby() -> None:
    """Чувствительность и специфичность клинических признаков острого аппендицита."""
    proby = [
        "Перкуторная болезненность\n(Golledge, 1996)",
        "Симптом Щёткина — Блюмберга\n(Golledge, 1996)",
        "Кашлевой толчок (Данфи)\n(Golledge, 1996)",
        "Опускание на пятки (Маркла)\n(Ahn, 2016)",
        "Опускание на пятки (Маркла)\n(Menteş, 2010)",
        "Боль на неровностях дороги\n(Golledge, 1996)",
        "Боль на неровностях дороги\n(Ashdown, 2012)",
    ]
    sens = [57, 82, 82, 69, 85, 80, 97]
    spec = [86, 89, 50, 65, 30, 52, 30]

    fig, ax = plt.subplots(figsize=(7.8, 4.0))
    y = np.arange(len(proby))
    h = 0.35
    b1 = ax.barh(y + h / 2, sens, height=h, color=KRASNYY, label="Чувствительность, %", zorder=3)
    b2 = ax.barh(y - h / 2, spec, height=h, color=SINIY, label="Специфичность, %", zorder=3)
    for b, v in zip(b1, sens):
        ax.text(b.get_width() + 1.2, b.get_y() + b.get_height() / 2, f"{v} %",
                va="center", ha="left", fontsize=7.6, fontweight="bold", color=KRASNYY)
    for b, v in zip(b2, spec):
        ax.text(b.get_width() + 1.2, b.get_y() + b.get_height() / 2, f"{v} %",
                va="center", ha="left", fontsize=7.6, fontweight="bold", color=SINIY)
    ax.set_yticks(y)
    ax.set_yticklabels(proby, fontsize=7.7)
    ax.set_xlim(0, 110)
    ax.set_xlabel("Диагностический показатель, %")
    ax.grid(axis="x", color="#dfe4e6", lw=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.46, 1.10), frameon=False, fontsize=7.8, ncol=2)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris2_diagnostika_i_proby.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_tochki_i_polozheniya()
    ris2_diagnostika_i_proby()
    print("Построены 2 иллюстрации в", OUT_DIR)

#!/usr/bin/env python3
"""Иллюстрации к чек-листу «Подозрение на острый аппендицит».

    python postroit.py

Строит две схемы (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_tochki_i_polozheniya.png — топографические ориентиры (точка
     Мак-Бурнея, точка Ланца, точка Кера для разграничения) и атипичные
     положения червеобразного отростка (тазовое, ретроцекальное,
     подпечёночное, медиальное).
  2. ris2_diagnostika_i_proby.png — сопоставление диагностической
     чувствительности и специфичности клинических проб (лежачие полицейские,
     пятки Маркла, кашель, Щёткин, псоас, запирательный симптом Коупа).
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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 4.3), gridspec_kw={"width_ratios": [1.05, 1.0]})

    # === Панель А: передняя брюшная стенка (вид спереди: справа на рисунке левая сторона пациента) ===
    ax1.set_xlim(-3.2, 3.2)
    ax1.set_ylim(-3.2, 3.3)
    ax1.set_aspect("equal")
    ax1.axis("off")

    # Контур торса / живота
    torso_x = [-2.2, -2.05, -2.15, -2.25, -1.75, 0.0, 1.75, 2.25, 2.15, 2.05, 2.2]
    torso_y = [2.6, 1.2, 0.0, -1.1, -2.4, -2.85, -2.4, -1.1, 0.0, 1.2, 2.6]
    ax1.plot(torso_x, torso_y, color=SERYY, lw=1.4, zorder=1)

    # Рёберные дуги
    rx = np.linspace(0, 2.05, 60)
    ry = 2.45 - 0.52 * (rx ** 1.35)
    ax1.plot(-rx, ry, color="#566573", lw=1.5, zorder=2)
    ax1.plot(rx, ry, color="#566573", lw=1.5, zorder=2)

    # Срединная линия и пупок
    ax1.plot([0, 0], [2.45, -2.75], color="#d5dbdb", lw=1.0, ls=":", zorder=1)
    pupok = (0.0, 0.15)
    ax1.scatter([pupok[0]], [pupok[1]], s=36, color=TEMNYY, zorder=5)
    ax1.text(0.18, 0.30, "Пупок", fontsize=7.6, color=TEMNYY)

    # Правая и левая передние верхние ости подвздошной кости (ASIS)
    # Вид спереди: правая сторона пациента — слева на схеме (x < 0)
    asis_r = (-1.85, -1.25)
    asis_l = (1.85, -1.25)
    ax1.scatter([asis_r[0], asis_l[0]], [asis_r[1], asis_l[1]], s=34, color=SINIY, marker="D", zorder=5)
    ax1.text(-1.95, -1.62, "Правая\nподвзд. ость", ha="center", va="top", fontsize=7.1, color=SINIY)
    ax1.text(1.95, -1.62, "Левая\nподвзд. ость", ha="center", va="top", fontsize=7.1, color=SINIY)

    # Линия пупок — правая ASIS (для Мак-Бурнея)
    ax1.plot([pupok[0], asis_r[0]], [pupok[1], asis_r[1]], color=KRASNYY, lw=1.2, ls="--", zorder=3)
    # Точка Мак-Бурнея: граница наружной 1/3 и средних 2/3 от пупка к правой ASIS
    mb = (pupok[0] + 2/3 * (asis_r[0] - pupok[0]), pupok[1] + 2/3 * (asis_r[1] - pupok[1]))
    ax1.scatter([mb[0]], [mb[1]], s=65, color=KRASNYY, edgecolor="white", lw=1.2, zorder=6)
    ax1.annotate("Точка Мак-Бурнея\n(граница наружной\nи средней 1/3)",
                 xy=mb, xytext=(-2.95, 0.45), fontsize=7.4, fontweight="bold", color=KRASNYY,
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="#fdedec", edgecolor=KRASNYY, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.0), zorder=7)

    # Межостистая линия (linea bispinalis) для точки Ланца
    ax1.plot([asis_r[0], asis_l[0]], [asis_r[1], asis_l[1]], color=ORANZH, lw=1.2, ls="--", zorder=3)
    # Точка Ланца: граница правой наружной 1/3 и средней 1/3 межостистой линии
    lanz = (asis_r[0] + (asis_l[0] - asis_r[0]) / 3.0, asis_r[1])
    ax1.scatter([lanz[0]], [lanz[1]], s=65, color=ORANZH, edgecolor="white", lw=1.2, zorder=6)
    ax1.annotate("Точка Ланца\n(граница правой и средней\n1/3 межостистой линии)",
                 xy=lanz, xytext=(-0.35, -2.55), ha="center", fontsize=7.3, fontweight="bold", color=ORANZH,
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="#fef5e7", edgecolor=ORANZH, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=ORANZH, lw=1.0), zorder=7)

    # Подписи сторон пациента
    ax1.text(-2.65, 2.85, "ПРАВО", fontsize=7.8, fontweight="bold", color=SERYY, ha="center")
    ax1.text(2.65, 2.85, "ЛЕВО", fontsize=7.8, fontweight="bold", color=SERYY, ha="center")

    ax1.set_title("А. Ориентиры передней брюшной стенки", fontsize=9.2, pad=4)

    # === Панель Б: расположение отростка и проекция боли ===
    ax2.set_xlim(-3.0, 3.2)
    ax2.set_ylim(-3.1, 3.1)
    ax2.set_aspect("equal")
    ax2.axis("off")

    # Слепая кишка в центре (схема)
    cecum = Ellipse((0.0, 0.0), 1.35, 1.85, facecolor=SVETLO_SINIY, edgecolor=SINIY, lw=1.6, zorder=3)
    ax2.add_patch(cecum)
    ax2.text(0.0, 0.05, "Слепая\nкишка", ha="center", va="center", fontsize=8.0, fontweight="bold", color=SINIY, zorder=4)

    # 4 вектора положения отростка
    polozh = [
        # (dx, dy, label, sub, color, box_xy)
        (-0.35, 1.65, "Ретроцекальное\n(и подпечёночное)", "Мягкий живот, боль в боку/\nпояснице, псоас-симптом", ORANZH, (-0.25, 2.55)),
        (0.15, -1.75, "Тазовое", "Боль по центру над лобком,\nдизурия, симптом Коупа", KRASNYY, (0.05, -2.55)),
        (1.65, 0.25, "Медиальное\n(межкишечное)", "Ранний парез, вздутие,\nсходство с ОКН", SINIY, (2.15, 0.95)),
        (-1.60, -0.55, "Нисходящее\n(типичное, ППО)", "Классическая точка\nМак-Бурнея / Ланца", ZELENYY, (-1.95, -1.35)),
    ]
    for dx, dy, ttl, sub, col, bxy in polozh:
        arr = FancyArrowPatch((0.25 * dx, 0.25 * dy), (dx, dy),
                              arrowstyle="-|>", mutation_scale=13, color=col, lw=2.2, zorder=5)
        ax2.add_patch(arr)
        ax2.text(bxy[0], bxy[1], f"{ttl}\n{sub}", ha="center", va="center", fontsize=7.0,
                 color=TEMNYY,
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=col, lw=1.0), zorder=6)

    ax2.set_title("Б. Варианты положения отростка и «маски»", fontsize=9.2, pad=4)

    fig.tight_layout(w_pad=0.8)
    fig.savefig(os.path.join(OUT_DIR, "ris1_tochki_i_polozheniya.png"))
    plt.close(fig)


def ris2_diagnostika_i_proby() -> None:
    """Чувствительность и специфичность основных клинических проб при аппендиците."""
    proby = [
        "Запирательный (Коупа)\n[тазовое положение]",
        "Псоас-симптом (Образцова)\n[ретроцекальное]",
        "Перкуторная болезненность\n(Golledge, 1996)",
        "Симптом Щёткина — Блюмберга\n(Golledge, 1996)",
        "Кашлевой толчок (Данфи)\n(Golledge, 1996)",
        "Проба с пятками (Маркла)\n(Menteş, 2010)",
        "«Лежачие полицейские»\n(Ashdown, BMJ 2012)",
    ]
    sens = [15, 20, 57, 82, 82, 85, 97]
    spec = [92, 86, 86, 89, 50, 30, 30]

    fig, ax = plt.subplots(figsize=(7.8, 3.9))
    y = np.arange(len(proby))
    h = 0.35

    b1 = ax.barh(y + h / 2, sens, height=h, color=KRASNYY, label="Чувствительность, % (выше — лучше для исключения)", zorder=3)
    b2 = ax.barh(y - h / 2, spec, height=h, color=SINIY, label="Специфичность, % (выше — лучше для подтверждения)", zorder=3)

    for b, v in zip(b1, sens):
        txt = f"~{v} %" if v <= 20 else f"{v} %"
        ax.text(b.get_width() + 1.2, b.get_y() + b.get_height() / 2, txt,
                va="center", ha="left", fontsize=7.6, fontweight="bold", color=KRASNYY)
    for idx, (b, v) in enumerate(zip(b2, spec)):
        txt = f"~{v} %" if idx < 2 else f"{v} %"
        ax.text(b.get_width() + 1.2, b.get_y() + b.get_height() / 2, txt,
                va="center", ha="left", fontsize=7.6, fontweight="bold", color=SINIY)

    ax.set_yticks(y)
    ax.set_yticklabels(proby, fontsize=7.7)
    ax.set_xlim(0, 112)
    ax.set_xlabel("Диагностический показатель по данным клинических исследований, %")
    ax.grid(axis="x", color="#dfe4e6", lw=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.46, 1.15), frameon=False, fontsize=7.7, ncol=1)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris2_diagnostika_i_proby.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_tochki_i_polozheniya()
    ris2_diagnostika_i_proby()
    print("Построены 2 иллюстрации в", OUT_DIR)

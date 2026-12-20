#!/usr/bin/env python3
"""Иллюстрации к клиническому разбору «Глубокая кома с внезапным пробуждением при приёме
неизвестного психоактивного вещества».

    python postroit.py

Строит две схемы (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_porog_soznaniya.png — схема пороговой зависимости уровня сознания
     от концентрации ГОМК (без количественных значений) и последовательность
     состояний пациента в наблюдении.
  2. ris2_gabapentin_vs_gamkb.png — насыщаемая биодоступность габапентина
     в сравнении с прегабалином (Bockbrader 2010) и рецепторные мишени
     габапентина, ГОМК и её предшественников, баклофена.
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.edgecolor": "#95a5a6",
    "axes.labelcolor": "#1c2833",
    "axes.titlesize": 9.5,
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


def ris1_porog_soznaniya() -> None:
    """Панель А: схема пороговой зависимости сознания от концентрации ГОМК. Панель Б: последовательность состояний."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.7), gridspec_kw={"width_ratios": [1.0, 1.25]})

    c = np.linspace(0, 1, 400)
    uroven = 1.0 / (1.0 + np.exp((c - 0.5) / 0.035))
    ax1.axvspan(0, 0.42, color=SVETLO_ZELENYY, alpha=0.45, zorder=0)
    ax1.axvspan(0.42, 0.58, color=SVETLO_ORANZH, alpha=0.55, zorder=0)
    ax1.axvspan(0.58, 1.0, color=SVETLO_KRASNYY, alpha=0.40, zorder=0)
    ax1.plot(c, uroven, color=KRASNYY, lw=2.4, zorder=3)
    ax1.text(0.21, 0.55, "Ясное сознание,\nвозбуждение", ha="center", fontsize=7.4, fontweight="bold", color=ZELENYY)
    ax1.text(0.5, 1.05, "Узкий диапазон\nперехода", ha="center", fontsize=7.2, fontweight="bold", color=ORANZH)
    ax1.text(0.79, 0.55, "Глубокая кома", ha="center", fontsize=7.4, fontweight="bold", color=KRASNYY)
    ax1.set_xlim(0, 1)
    ax1.set_ylim(-0.08, 1.22)
    ax1.set_xticks([])
    ax1.set_yticks([0, 1])
    ax1.set_yticklabels(["Кома", "Ясное"])
    ax1.set_xlabel("Концентрация ГОМК в ЦНС (условные единицы)")
    ax1.set_ylabel("Уровень сознания")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.set_title("А. Схема зависимости «концентрация — эффект»", fontsize=9.0, pad=6)

    urovni = {"Кома": 0, "Сознание\nсохранено": 1, "Возбуждение": 2}
    etapy = [
        ("~14:00\nскамейка", "Кома", "нет реакции"),
        ("1-й осмотр", "Возбуждение", "зрачки широкие,\nЧСС 110"),
        ("2-й осмотр", "Сознание\nсохранено", "уголь"),
        ("Повторный\nвызов", "Кома", "зрачки узкие,\nнет роговичного"),
        ("Укладка на\nносилки", "Возбуждение", "внезапное\nпробуждение"),
        ("~20:00\nстационар", "Сознание\nсохранено", "ясное сознание"),
    ]
    x = np.arange(len(etapy))
    y = [urovni[e[1]] for e in etapy]
    cveta = {0: KRASNYY, 1: SINIY, 2: ZELENYY}
    ax2.step(x, y, where="mid", color=SERYY, lw=1.2, zorder=2)
    for xi, yi, e in zip(x, y, etapy):
        ax2.scatter([xi], [yi], s=70, color=cveta[yi], edgecolor="white", lw=1.2, zorder=4)
        ax2.text(xi, yi + 0.22 if yi < 2 else yi - 0.42, e[2], ha="center", va="bottom" if yi < 2 else "top",
                 fontsize=6.6, color=TEMNYY)
    ax2.set_xticks(x)
    ax2.set_xticklabels([e[0] for e in etapy], fontsize=6.9)
    ax2.set_yticks([0, 1, 2])
    ax2.set_yticklabels(list(urovni.keys()), fontsize=7.2)
    ax2.set_ylim(-0.45, 2.6)
    ax2.set_xlim(-0.5, len(etapy) - 0.5)
    ax2.grid(axis="y", color="#dfe4e6", lw=0.6, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_title("Б. Последовательность состояний в наблюдении", fontsize=9.0, pad=6)

    fig.tight_layout(w_pad=1.2)
    fig.savefig(os.path.join(OUT_DIR, "ris1_porog_soznaniya.png"))
    plt.close(fig)


def ris2_gabapentin_vs_gamkb() -> None:
    """Биодоступность габапентина vs прегабалина при росте дозы (Bockbrader 2010) и схема рецепторных мишеней."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.55), gridspec_kw={"width_ratios": [1.05, 1.1]})

    # Панель А: насыщаемая биодоступность габапентина (данные Bockbrader et al., Clin Pharmacokinet 2010)
    dozy = ["900\nмг/сут", "1200\nмг/сут", "2400\nмг/сут", "3600\nмг/сут"]
    x = np.arange(len(dozy))
    gaba_bio = [60, 47, 34, 33]
    preg_bio = [90, 90, 90, 90]

    w = 0.35
    b1 = ax1.bar(x - w / 2, gaba_bio, width=w, color=SINIY, label="Габапентин (насыщаемый LAT1)", zorder=3)
    b2 = ax1.bar(x + w / 2, preg_bio, width=w, color=SERYY, alpha=0.75, label="Прегабалин (линейная ≥ 90 %)", zorder=3)

    for b, v in zip(b1, gaba_bio):
        ax1.text(b.get_x() + b.get_width() / 2, v + 2.0, f"{v} %", ha="center", va="bottom",
                 fontsize=7.6, fontweight="bold", color=SINIY)
    for b in b2:
        ax1.text(b.get_x() + b.get_width() / 2, 92.0, "≥90 %", ha="center", va="bottom",
                 fontsize=7.1, color=SERYY)

    ax1.set_xticks(x)
    ax1.set_xticklabels(dozy, fontsize=7.8)
    ax1.set_ylim(0, 112)
    ax1.set_ylabel("Абсолютная биодоступность, %")
    ax1.grid(axis="y", color="#dfe4e6", lw=0.6, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, 1.15), frameon=False, fontsize=7.2, ncol=1)
    ax1.set_title("А. Насыщаемое всасывание габапентина", fontsize=9.0, pad=34)

    # Панель Б: Схема мишеней (почему 1,5 г габапентина ≠ кома без стволовых рефлексов)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")

    bloki = [
        (0.2, 6.8, 9.6, 2.7, SVETLO_SINIY, SINIY,
         "Габапентин (5 капсул или таблеток: 1,5–4 г)",
         "Мишень: α2δ-субъединица Ca²⁺-каналов (не рецептор ГАМК).\nНасыщаемое всасывание: биодоступность падает с ростом дозы.\nПри сохранных почках кому со стволовой арефлексией не вызывает."),
        (0.2, 3.55, 9.6, 2.75, SVETLO_ORANZH, ORANZH,
         "ГОМК, ГБЛ, 1,4-бутандиол",
         "Мишень: преимущественно ГАМК-B-рецепторы (слабый агонист).\nНасыщаемая кинетика, T½ 20–60 мин; миоз, брадикардия.\nКома с сохранным дыханием, внезапное пробуждение."),
        (0.2, 0.3, 9.6, 2.75, SVETLO_KRASNYY, KRASNYY,
         "Баклофен (таблетки, передозировка ≥ 200 мг)",
         "Мишень: прямой селективный агонист ГАМК-B.\nКома, делирий, судороги, АГ; описана имитация\nсмерти мозга; кома обычно длительная (реанимация)."),
    ]
    for bx, by, bw, bh, fc, ec, ttl, txt in bloki:
        box = FancyBboxPatch((bx, by), bw, bh, boxstyle="round,pad=0.16",
                             facecolor=fc, edgecolor=ec, lw=1.3, zorder=2)
        ax2.add_patch(box)
        ax2.text(bx + 0.25, by + bh - 0.38, ttl, fontsize=7.6, fontweight="bold", color=ec, va="top", zorder=3)
        ax2.text(bx + 0.25, by + bh - 0.98, txt, fontsize=6.85, color=TEMNYY, va="top", linespacing=1.28, zorder=3)

    ax2.set_title("Б. Рецепторные мишени и клинический профиль", fontsize=9.0, pad=6)

    fig.tight_layout(w_pad=1.0)
    fig.savefig(os.path.join(OUT_DIR, "ris2_gabapentin_vs_gamkb.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_porog_soznaniya()
    ris2_gabapentin_vs_gamkb()
    print("Построены 2 иллюстрации в", OUT_DIR)

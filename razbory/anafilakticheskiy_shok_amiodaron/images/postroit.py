#!/usr/bin/env python3
"""Иллюстрации к клиническому разбору «Анафилактический шок при внутривенном введении».

    python postroit.py

Строит две схемы (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_patogenez_i_poza.png — двухпанельная вертикальная схема:
     А — динамика потери плазменного объёма (до 35 % за 10 мин, Fisher 1986),
         окно ложной стабилизации после в/м эпинефрина и риск повторного коллапса;
     Б — влияние вертикализации на венозный возврат и рефлекс Бецольда — Яриша
         (Pumphrey 2003).
  2. ris2_oshibki_i_taktika.png — двухпанельная вертикальная схема:
     А — структура причин смерти при анафилаксии (Pumphrey 2003, n = 196);
     Б — временная шкала начала клинического эффекта препаратов при анафилаксии.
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
    "font.size": 8.4,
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
KRASNYY = "#a93226"
ORANZH = "#ca6f1e"
ZELENYY = "#1e8449"
SERYY = "#566573"


def ris1_patogenez_i_poza() -> None:
    """Вертикальная двухпанельная схема: окно ложной стабилизации (А) и вертикализация (Б)."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(8.8, 7.6),
        gridspec_kw={"height_ratios": [1.05, 1.15], "hspace": 0.34},
    )

    # Панель А: Схематическая траектория САД и эффективного ОЦК
    t = np.linspace(0, 35, 350)
    ock_bez = 100 - 35 * (1 - np.exp(-t / 4.2))
    ock_s = np.where(t < 6, ock_bez, ock_bez + 22 * (1 - np.exp(-(t - 6) / 10.0)))

    sad = np.piecewise(
        t,
        [t < 2, (t >= 2) & (t < 8), (t >= 8) & (t < 15), t >= 15],
        [
            lambda x: 95 - 22.5 * x,
            lambda x: 50 + 70 * (1 - np.exp(-(x - 2) / 2.2)),
            lambda x: 118 - 1.2 * (x - 8),
            lambda x: 109.6 - 48 * (1 - np.exp(-(x - 15) / 5.5)),
        ],
    )

    ax1.axvspan(7, 16, color="#fef5e7", alpha=0.95, zorder=0)
    ax1.axhline(80, color=KRASNYY, ls="--", lw=0.9, alpha=0.75)
    ax1.text(34.6, 77.6, "Порог САД < 80 (приказ № 535)",
             ha="right", va="top", fontsize=7.2, color=KRASNYY)

    ax1.plot(t, sad, color=KRASNYY, lw=2.2, label="САД (мм рт. ст., без инфузии)")
    ax1.plot(t, ock_bez, color=ORANZH, lw=1.9, ls="-.", label="Эффективный ОЦК без инфузии (%)")
    ax1.plot(t, ock_s, color=ZELENYY, lw=1.9, ls=":", label="Эффективный ОЦК с инфузией с 6-й мин (%)")

    ax1.annotate("Укол эпинефрина\n0,5 мг в/м (бедро)", xy=(2.1, 52), xytext=(4.8, 39),
                 fontsize=7.5, fontweight="bold", color=SINIY,
                 arrowprops=dict(arrowstyle="->", color=SINIY, lw=1.1))
    ax1.text(11.5, 128, "Окно ложной стабилизации\n(САД ~110–120 при дефиците ОЦК)",
             ha="center", va="top", fontsize=7.6, fontweight="bold", color=ORANZH)
    ax1.annotate("Повторное снижение САД при спаде\nдействия эпинефрина или вертикализации",
                 xy=(23.5, 72), xytext=(17.2, 41),
                 fontsize=7.4, fontweight="bold", color=KRASNYY,
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.1))

    ax1.set_xlim(0, 35)
    ax1.set_ylim(30, 136)
    ax1.set_xlabel("Время от начала реакции, мин (схематически)")
    ax1.set_ylabel("САД (мм рт. ст.) / ОЦК (%)")
    ax1.set_title("А. Транссудация плазмы (Fisher, 1986) и окно ложной стабилизации")
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(color="#e5e8e8", lw=0.5)
    ax1.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.95)

    # Панель Б: Цепочка вертикализации по Памфри (2003)
    ax2.set_xlim(0, 12)
    ax2.set_ylim(0, 10.4)
    ax2.axis("off")
    ax2.set_title("Б. Механизм «синдрома пустого желудочка» при вертикализации (Pumphrey, 2003)")

    boxes = [
        (0.3, 8.45, 11.4, 1.45, "#fdedec", KRASNYY,
         "Вертикализация или посадка со спущенными ногами\n(вставание за документами, пересаживание на стул, ходьба до лифта)"),
        (0.3, 6.40, 11.4, 1.45, "#fef5e7", ORANZH,
         "Гравитационное депонирование крови в расширенных венах ног и таза\nна фоне утраты до 35 % плазменного объёма в интерстиций за 10 мин"),
        (0.3, 4.35, 11.4, 1.45, "#fef5e7", ORANZH,
         "Спадение нижней полой вены (НПВ):\nпрекращение венозного возврата к правому сердцу"),
        (0.3, 2.30, 11.4, 1.45, "#fdedec", KRASNYY,
         "Сокращение пустого левого желудочка → рефлекс Бецольда — Яриша\n(парадоксальная брадикардия) + падение коронарной перфузии → ЭАБП / остановка"),
        (0.3, 0.25, 11.4, 1.45, "#eafaf1", ZELENYY,
         "Профилактика: горизонтальное положение с приподнятыми ногами;\nпри ведущем бронхоспазме без шока — полусидя, ноги не опускать"),
    ]
    for x, y, w, h, bg, ec, txt in boxes:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.18",
                               facecolor=bg, edgecolor=ec, linewidth=1.1)
        ax2.add_patch(patch)
        ax2.text(x + w / 2, y + h / 2, txt, ha="center", va="center",
                 fontsize=7.8, color=TEMNYY, linespacing=1.32,
                 fontweight="bold" if ec in (KRASNYY, ZELENYY) else "normal")

    for y_start, y_end in [(8.40, 7.90), (6.35, 5.85), (4.30, 3.80)]:
        arr = FancyArrowPatch((6.0, y_start), (6.0, y_end),
                              arrowstyle="-|>", mutation_scale=12, color=SERYY, lw=1.2)
        ax2.add_patch(arr)

    fig.savefig(os.path.join(OUT_DIR, "ris1_patogenez_i_poza.png"))
    plt.close(fig)


def ris2_oshibki_i_taktika() -> None:
    """Вертикальная двухпанельная схема: причины смерти (Pumphrey 2003) и скорость препаратов."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(8.8, 6.8),
        gridspec_kw={"height_ratios": [1.15, 1.0], "hspace": 0.42},
    )

    # Панель А: Причины 196 летальных исходов (Pumphrey 2003)
    cats = [
        "Шок (из них 38 в сочетании с удушьем)",
        "Асфиксия: нижние ДП (бронхоспазм)",
        "Асфиксия: верхние + нижние или неуточн.",
        "Асфиксия: верхние ДП (отёк гортани)",
        "Осложнения ДВС-синдрома",
        "Передозировка эпинефрина (в/в болюсы)",
    ][::-1]
    counts = [88, 49, 25, 22, 7, 5][::-1]
    pcts = [c / 196 * 100 for c in counts]
    cols = [KRASNYY, ORANZH, ORANZH, SINIY, SERYY, "#7d3c98"][::-1]

    y = np.arange(len(cats))
    bars = ax1.barh(y, counts, height=0.58, color=cols, alpha=0.88)
    for b, c, p in zip(bars, counts, pcts):
        ax1.text(c + 1.5, b.get_y() + b.get_height() / 2,
                 f"{c} ({p:.1f} %)".replace(".", ","),
                 va="center", ha="left", fontsize=8.0, fontweight="bold", color=TEMNYY)
    ax1.set_yticks(y)
    ax1.set_yticklabels(cats, fontsize=8.1)
    ax1.set_xlim(0, 108)
    ax1.set_xlabel("Число летальных исходов (из n = 196)")
    ax1.set_title("А. Структура причин смерти при анафилаксии (Pumphrey, 2003)")
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(axis="x", color="#e5e8e8", lw=0.6)

    # Панель Б: Логарифмическая шкала времени начала клинического эффекта препаратов
    meds = [
        "Эпинефрин в/м (бедро, пик Cmax 5–10 мин)",
        "Кристаллоиды в/в (500–1000 мл струйно)",
        "Сальбутамол небул. (при бронхоспазме)",
        "H₁-блокаторы в/в (только кожные симптомы)",
        "ГКС в/в (геномный противовоспалит. эффект)",
    ][::-1]
    starts = [1.5, 2.0, 5.0, 15.0, 120.0][::-1]
    ends = [10.0, 15.0, 15.0, 60.0, 360.0][::-1]
    labels_t = ["1–10 мин", "2–15 мин", "5–15 мин", "15–60 мин", "2–6 ч"][::-1]
    mcols = [ZELENYY, SINIY, SINIY, ORANZH, KRASNYY][::-1]

    y2 = np.arange(len(meds))
    for i, (s, e, lbl, c) in enumerate(zip(starts, ends, labels_t, mcols)):
        ax2.barh(i, e - s, left=s, height=0.52, color=c, alpha=0.86)
        ax2.text(e * 1.15, i, lbl, va="center", ha="left",
                 fontsize=8.0, fontweight="bold", color=TEMNYY)

    ax2.axvline(5, color=KRASNYY, ls="--", lw=1.0, alpha=0.8)
    ax2.text(5.4, 0.08, "Интервал до повторной в/м дозы эпинефрина (5 мин)", ha="left", va="bottom",
             fontsize=7.4, color=KRASNYY, fontweight="bold")

    ax2.set_xscale("log")
    ax2.set_xlim(1, 1400)
    ax2.set_xticks([1, 5, 15, 60, 240, 600])
    ax2.set_xticklabels(["1", "5", "15", "60", "240", "600"])
    ax2.set_yticks(y2)
    ax2.set_yticklabels(meds, fontsize=8.0)
    ax2.set_xlabel("Время от введения до клинического эффекта, мин (логарифмическая шкала)")
    ax2.set_title("Б. Временной профиль действия препаратов при анафилактическом шоке")
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.grid(axis="x", color="#e5e8e8", lw=0.6)

    fig.savefig(os.path.join(OUT_DIR, "ris2_oshibki_i_taktika.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_patogenez_i_poza()
    ris2_oshibki_i_taktika()
    print("OK:", OUT_DIR)

#!/usr/bin/env python3
"""Иллюстрации к чек-листу «Оценка кровопотери и геморрагический шок».

    python postroit.py

Строит две схемы (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_dinamika_kompensacii.png — фазы гемодинамического ответа при острой
     кровопотере (сужение пульсового давления, рост ШИ, обвал САД, зоны ATLS).
  2. ris2_shkaly_i_porogi.png — сопоставление шкал: ATLS (10-е изд.),
     отечественная схема степеней шока, валидированный шоковый индекс
     (Mutschler 2013, n = 21 853) и пороги тактики по приказу ДЗМ № 535.
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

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


def ris1_dinamika_kompensacii() -> None:
    """Гемодинамическая траектория острой кровопотери у взрослого (70 кг, ОЦК ~ 5 л)."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.4, 5.8), sharex=True,
                                   gridspec_kw={"height_ratios": [1.45, 1.0], "hspace": 0.14})

    x = np.linspace(0, 48, 240)

    zones = [
        (0, 15, "#eef7f1", "Класс I\n< 15 %"),
        (15, 30, "#fef9e7", "Класс II\n15–30 %"),
        (30, 40, "#fdebd0", "Класс III\n31–40 %"),
        (40, 48, "#fadbd8", "Класс IV\n> 40 %"),
    ]
    for ax in (ax1, ax2):
        for a, b, col, _ in zones:
            ax.axvspan(a, b, color=col, alpha=0.75, zorder=0)
        for v in (15, 30, 40):
            ax.axvline(v, color="#b2babb", ls="--", lw=0.9, zorder=1)

    sad = 122 - 4 * (1 / (1 + np.exp(-(x - 18) / 4))) - 68 * (1 / (1 + np.exp(-(x - 34) / 4.2)))
    dad = 74 + 13 * np.exp(-((x - 22) / 9.5) ** 2) - 42 * (1 / (1 + np.exp(-(x - 37) / 4.0)))
    chss = 72 + 78 * (1 / (1 + np.exp(-(x - 24) / 7.5)))
    shi = chss / sad

    # Верхняя панель
    ax1.fill_between(x, dad, sad, color=SINIY, alpha=0.14, label="Пульсовое давление (САД − ДАД)")
    ax1.plot(x, sad, color=SINIY, lw=2.3, label="САД (мм рт. ст.)")
    ax1.plot(x, dad, color="#5499c7", lw=1.8, ls="-.", label="ДАД (мм рт. ст.)")
    ax1.plot(x, chss, color=KRASNYY, lw=2.2, label="ЧСС (уд/мин)")

    # Порог приказа ДЗМ № 535 — подпись справа над пунктиром
    ax1.axhline(80, color=TEMNYY, ls=":", lw=1.2)
    ax1.text(47.3, 82.8, "Порог приказа № 535: САД 80 мм рт. ст.", fontsize=7.5,
             color=TEMNYY, fontweight="bold", ha="right",
             bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.82))

    # Аннотация 1: сужение пульсового давления — в чистой зоне снизу в классе II
    ax1.annotate("Сужение пульсового давления\n(рост ДАД при сохранном САД)",
                 xy=(22.0, 86.5), xytext=(22.5, 58.0),
                 fontsize=7.6, color=SINIY, fontweight="bold", ha="center",
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#aed6f1", alpha=0.9),
                 arrowprops=dict(arrowstyle="->", color=SINIY, lw=1.1))

    # Аннотация 2: срыв компенсации — стрелка выше пунктира (y=80)
    ax1.annotate("Срыв компенсации:\nбыстрое падение САД",
                 xy=(32.0, 93.5), xytext=(41.0, 115.0),
                 fontsize=7.6, color=KRASNYY, fontweight="bold", ha="center",
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#f5b7b1", alpha=0.9),
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.1))

    for a, b, _, lbl in zones:
        ax1.text((a + b) / 2, 173, lbl, ha="center", va="top", fontsize=8.0, fontweight="bold", color=TEMNYY)

    ax1.set_ylim(25, 178)
    ax1.set_ylabel("мм рт. ст. / уд/мин")
    ax1.set_title("Физиологическая компенсация при острой кровопотере (схема для взрослого без β-блокаторов)")
    ax1.legend(loc="lower left", fontsize=7.4, frameon=True, facecolor="white", framealpha=0.94, ncol=2)
    ax1.grid(axis="y", color="#e5e8e8", lw=0.6)

    # Нижняя панель: Шоковый индекс
    ax2.plot(x, shi, color=ORANZH, lw=2.4, label="Шоковый индекс (ЧСС / САД)")
    ax2.axhline(0.6, color=ZELENYY, ls="--", lw=1.0)
    ax2.text(47.3, 0.45, "0,6 — верхняя граница нормы", fontsize=7.4, color=ZELENYY, fontweight="bold", ha="right")

    ax2.axhline(1.0, color=ORANZH, ls="--", lw=1.0)
    ax2.text(0.8, 1.05, "1,0 — группа III (умеренный шок, потребность в трансфузии)", fontsize=7.4, color=ORANZH, fontweight="bold")

    ax2.axhline(1.4, color=KRASNYY, ls="--", lw=1.0)
    ax2.text(0.8, 1.45, "1,4 — группа IV (тяжёлый шок)", fontsize=7.4, color=KRASNYY, fontweight="bold")

    ax2.set_ylim(0.35, 2.30)
    ax2.set_xlim(0, 48)
    ax2.set_ylabel("Шоковый индекс")
    ax2.set_xlabel("Острая потеря ОЦК, %  (для массы тела 70 кг: 15 % ≈ 750 мл, 30 % ≈ 1500 мл, 40 % ≈ 2000 мл)")
    ax2.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.94)
    ax2.grid(axis="y", color="#e5e8e8", lw=0.6)

    fig.savefig(os.path.join(OUT_DIR, "ris1_dinamika_kompensacii.png"))
    plt.close(fig)


def ris2_shkaly_i_porogi() -> None:
    """Сопоставление шкал оценки кровопотери и шока на единой оси потери ОЦК."""
    fig, ax = plt.subplots(figsize=(9.8, 4.9))
    ax.set_xlim(0, 52)
    ax.set_ylim(-0.35, 5.55)
    ax.axis("off")

    ax.text(26, 5.40, "Сопоставление четырёх шкал оценки кровопотери и порогов тактики",
            ha="center", va="top", fontsize=10.2, fontweight="bold", color=TEMNYY)

    x0, x1 = 12.2, 51.2
    def mx(pct: float) -> float:
        return x0 + (pct / 50.0) * (x1 - x0)

    # Линейка % ОЦК внизу
    y_axis = 0.45
    ax.plot([x0, x1], [y_axis, y_axis], color=TEMNYY, lw=1.3)
    for pct in (0, 10, 15, 20, 30, 40, 50):
        xx = mx(pct)
        ax.plot([xx, xx], [y_axis - 0.1, y_axis + 0.1], color=TEMNYY, lw=1.1)
        ax.text(xx, y_axis - 0.20, f"{pct} %", ha="center", va="top", fontsize=7.8, color=TEMNYY, fontweight="bold")
    ax.text((x0 + x1) / 2, -0.22, "Ориентировочная острая потеря ОЦК (%)", ha="center", va="bottom", fontsize=8.2, color=SERYY)

    def draw_row(y: float, title: str, subtitle: str, segs: list[tuple[float, float, str, str, str, float]]) -> None:
        h = 0.78
        ax.text(0.2, y + h * 0.62, title, ha="left", va="center", fontsize=8.2, fontweight="bold", color=TEMNYY)
        ax.text(0.2, y + h * 0.22, subtitle, ha="left", va="center", fontsize=7.1, color=SERYY, linespacing=1.15)
        for a, b, bg, fg, lbl, fs in segs:
            xa, xb = mx(a), mx(b)
            box = FancyBboxPatch((xa + 0.14, y), (xb - xa) - 0.28, h,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 facecolor=bg, edgecolor=fg, linewidth=1.1)
            ax.add_patch(box)
            ax.text((xa + xb) / 2, y + h / 2, lbl, ha="center", va="center",
                    fontsize=fs, color=TEMNYY, fontweight="bold", linespacing=1.18)

    # Строка 1: ATLS 10th ed.
    draw_row(4.1, "ATLS (10-е изд.)", "Классы кровопотери", [
        (0, 15, SVETLO_ZELENYY, ZELENYY, "Класс I (< 15 %)\nBD 0…−2", 7.3),
        (15, 30, "#fef9e7", ORANZH, "Класс II (15–30 %)\n↓ ПД · BD −2…−6", 7.3),
        (30, 40, SVETLO_ORANZH, ORANZH, "Класс III (31–40 %)\n↓ САД · BD −6…−10", 6.8),
        (40, 50, SVETLO_KRASNYY, KRASNYY, "Класс IV (> 40 %)\nBD < −10", 7.0),
    ])

    # Строка 2: Отечественная классификация шока (по Кейту / учебники СМП)
    draw_row(3.05, "Шок (отеч. схема)", "Степени шока", [
        (0, 15, "#f2f4f4", SERYY, "Компенсация\nбез шока", 7.3),
        (15, 20, SVETLO_ZELENYY, ZELENYY, "I ст.\n90–100", 6.8),
        (20, 30, "#fef9e7", ORANZH, "II ст.\nСАД 70–90", 7.2),
        (30, 40, SVETLO_ORANZH, ORANZH, "III ст.\nСАД < 70", 7.2),
        (40, 50, SVETLO_KRASNYY, KRASNYY, "IV ст.\nтерминальный", 7.0),
    ])

    # Строка 3: Валидированный шоковый индекс (Mutschler 2013)
    draw_row(2.0, "Шоковый индекс", "Mutschler 2013\n(n = 21 853)", [
        (0, 15, SVETLO_ZELENYY, ZELENYY, "Группа I: < 0,6\nнет шока", 7.2),
        (15, 30, "#fef9e7", ORANZH, "Группа II: 0,6–< 1,0\nлёгкий (скрытый)", 7.2),
        (30, 40, SVETLO_ORANZH, ORANZH, "Гр. III: 1,0–< 1,4\nумеренный", 6.8),
        (40, 50, SVETLO_KRASNYY, KRASNYY, "Гр. IV: ≥ 1,4\nтяжёлый", 6.9),
    ])

    # Строка 4: Приказ ДЗМ № 535 (пороги тактики на ДГЭ)
    draw_row(0.95, "Приказ ДЗМ № 535", "Тактика на ДГЭ\n(степеней нет)", [
        (0, 30, SVETLO_SINIY, SINIY, "САД > 80 мм рт. ст.: ТХА 1 г · 500 мл кап.\nцелевое САД ≤ 90 мм рт. ст. (при ЧМТ > 100)", 7.1),
        (30, 50, SVETLO_KRASNYY, KRASNYY, "САД < 80 (ЧМТ < 100): 1000 мл струйно\n2-я вена · норэпинефрин · ГЭК 500 мл", 6.8),
    ])

    fig.savefig(os.path.join(OUT_DIR, "ris2_shkaly_i_porogi.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_dinamika_kompensacii()
    ris2_shkaly_i_porogi()
    print("OK:", OUT_DIR)

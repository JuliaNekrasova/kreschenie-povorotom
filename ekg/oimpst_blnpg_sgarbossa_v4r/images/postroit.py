#!/usr/bin/env python3
"""Иллюстрации к ЭКГ-кейсу «ОИМпST на фоне БЛНПГ и правые грудные отведения V3R–V6R».

    python postroit.py

Строит три схемы для публикации (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_sgarbossa_proportsiya.png — принцип модифицированного критерия
     Смита — Сгарбосса: ожидаемая пропорциональная дискордантность при БЛНПГ
     (ST/S < 0,25) против чрезмерной дискордантной элевации (ST/S ≥ 0,25)
     и нанесение точек данного наблюдения (V1, V2, V3, V4R).
  2. ris2_vektor_v1_v4r.png — проекция вектора передне-перегородочного
     повреждения (ПМЖВ) в горизонтальной плоскости на V1–V2 и правые грудные
     отведения V3R–V6R с убывающим градиентом амплитуды.
  3. ris3_sravnenie_kriteriev.png — сопоставление чувствительности и специфичности
     оригинальных критериев Сгарбосса (1996), модифицированных критериев
     Смита — Сгарбосса (2012, 2015) и алгоритма BARCELONA (2020).
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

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
    """График ST vs |S| с границей модифицированного критерия Сгарбосса (ST/S = 0,25) и точками случая."""
    fig, ax = plt.subplots(figsize=(7.8, 4.1))

    s_vals = np.linspace(0, 32, 200)
    st_porog = 0.25 * s_vals
    st_orig = np.full_like(s_vals, 5.0)

    # Зоны
    ax.fill_between(s_vals, 0, st_porog, color=SVETLO_ZELENYY, alpha=0.45, zorder=1)
    ax.fill_between(s_vals, st_porog, 14.0, color=SVETLO_KRASNYY, alpha=0.40, zorder=1)

    # Пороговые линии
    ax.plot(s_vals, st_porog, color=KRASNYY, lw=2.2, label="Модифицированный порог Смита — Сгарбосса: ST / |S| = 0,25", zorder=3)
    ax.plot(s_vals, st_orig, color=SERYY, lw=1.5, ls="--", label="Оригинальный 3-й критерий Сгарбосса (1996): ST ≥ 5 мм (абсолютный)", zorder=3)

    # Точки нашего наблюдения (переведены в стандартный масштаб 10 мм/мВ по плёнке 5 мм/мВ)
    # V1: |S| ≈ 23 мм, ST ≈ 11 мм (ST/S ≈ 0,48)
    # V2: |S| ≈ 24 мм, ST ≈ 9,5 мм (ST/S ≈ 0,40)
    # V3R: |S| ≈ 23 мм, ST ≈ 7,0 мм (ST/S ≈ 0,30)
    # V4R: |S| ≈ 10 мм, ST ≈ 3,5 мм (ST/S ≈ 0,35)
    # III: |S| ≈ 8 мм, ST ≈ 2,0 мм (ST/S ≈ 0,25)
    tochki = [
        (23.0, 11.0, "V1 (ST/|S| ≈ 0,48)", (-6.4, 0.8), KRASNYY),
        (24.0, 9.5,  "V2 (ST/|S| ≈ 0,40)", (-8.2, -0.9), KRASNYY),
        (23.0, 7.0,  "V3R (ST/|S| ≈ 0,30)", (-9.8, -0.3), ORANZH),
        (10.0, 3.5,  "V4R (ST/|S| ≈ 0,35)", (-6.8, 2.7), ORANZH),
        (8.0,  2.0,  "III (ST/|S| ≈ 0,25)", (1.6, -1.0), SINIY),
    ]
    for sx, sy, lbl, (dx, dy), col in tochki:
        ax.scatter([sx], [sy], s=58, color=col, edgecolor="white", lw=1.2, zorder=5)
        ax.annotate(lbl, xy=(sx, sy), xytext=(sx + dx, sy + dy),
                    fontsize=7.8, fontweight="bold", color=col,
                    arrowprops=dict(arrowstyle="->", color=col, lw=0.9), zorder=6)

    # Пример ложноположительной зоны старого критерия 5 мм при глубоком S = 28 мм, ST = 5,5 мм
    ax.scatter([28.0], [5.5], s=48, color=ZELENYY, marker="s", edgecolor="white", lw=1.0, zorder=5)
    ax.annotate("Неосложнённая БЛНПГ:\nS = 28 мм, ST = 5,5 мм\n(ST/|S| = 0,20 — норма)",
                xy=(28.0, 5.5), xytext=(17.8, 1.3),
                fontsize=7.4, color=ZELENYY,
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=ZELENYY, lw=0.8),
                arrowprops=dict(arrowstyle="->", color=ZELENYY, lw=0.9), zorder=6)

    ax.text(2.0, 12.2, "Зона чрезмерной дискордантности\n(острая коронарная окклюзия)", fontsize=8.0, fontweight="bold", color="#7b241c")
    ax.text(14.5, 0.45, "Зона ожидаемой вторичной дискордантности при БЛНПГ", fontsize=7.8, fontweight="bold", color=ZELENYY)

    ax.set_xlim(0, 32)
    ax.set_ylim(0, 13.5)
    ax.set_xlabel("Глубина предшествующего зубца S (в пересчёте на 10 мм/мВ), мм")
    ax.set_ylabel("Элевация сегмента ST в точке J (10 мм/мВ), мм")
    ax.grid(True, color="#dfe4e6", lw=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.18), frameon=False, fontsize=7.8, ncol=1)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris1_sgarbossa_proportsiya.png"))
    plt.close(fig)


def ris2_vektor_v1_v4r() -> None:
    """Горизонтальная проекция грудной клетки: вектор повреждения V1–V2 и градиент по V3R–V6R."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.8), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # --- Левая панель: горизонтальное сечение грудной клетки ---
    ax1.set_xlim(-3.2, 3.2)
    ax1.set_ylim(-2.4, 3.0)
    ax1.set_aspect("equal")
    ax1.axis("off")

    # Контур грудной клетки (эллипс)
    th = np.linspace(0, 2 * np.pi, 240)
    ax1.plot(2.45 * np.cos(th), 1.85 * np.sin(th), color=SERYY, lw=1.3, ls="--", zorder=1)
    ax1.text(0, 2.38, "Кпереди (грудина)", ha="center", va="bottom", fontsize=7.8, color=SERYY)
    ax1.text(0, -2.18, "Кзади (позвоночник)", ha="center", va="top", fontsize=7.8, color=SERYY)
    ax1.text(-2.60, -1.05, "Правая\nсторона", ha="center", va="center", fontsize=7.5, color=SERYY)
    ax1.text(2.60, -1.05, "Левая\nсторона", ha="center", va="center", fontsize=7.5, color=SERYY)

    # Схематичные ЛЖ и ПЖ в центре (вид снизу / радиологическая горизонтальная плоскость: справа ЛЖ, слева ПЖ)
    lv = Circle((0.45, 0.10), 0.72, facecolor=SVETLO_SINIY, edgecolor=SINIY, lw=1.4, zorder=2)
    rv = Polygon([(-0.15, 0.75), (-0.75, 0.45), (-0.72, -0.35), (0.05, -0.58), (0.15, 0.50)],
                 closed=True, facecolor=SVETLO_ORANZH, edgecolor=ORANZH, lw=1.3, alpha=0.85, zorder=2)
    ax1.add_patch(rv)
    ax1.add_patch(lv)
    ax1.text(0.55, 0.08, "ЛЖ", ha="center", va="center", fontsize=8.5, fontweight="bold", color=SINIY, zorder=4)
    ax1.text(-0.42, 0.15, "ПЖ", ha="center", va="center", fontsize=8.5, fontweight="bold", color=ORANZH, zorder=4)

    # Передне-перегородочная зона повреждения (красная дуга между ЛЖ и ПЖ спереди)
    sep_x = np.linspace(-0.22, 0.48, 40)
    sep_y = 0.72 + 0.14 * np.cos((sep_x - 0.12) * 3.5)
    ax1.plot(sep_x, sep_y, color=KRASNYY, lw=4.5, solid_capstyle="round", zorder=5)

    # Вектор повреждения (направлен вперёд и чуть вправо — прямо на V1–V2, захватывая V3R–V4R)
    vec = FancyArrowPatch((0.12, 0.30), (-0.38, 1.72), arrowstyle="-|>", mutation_scale=15,
                          color=KRASNYY, lw=2.5, zorder=6)
    ax1.add_patch(vec)
    ax1.text(1.42, 1.25, "Вектор\nповреждения\n(перегородка /\nпередняя стенка)", ha="center", va="center",
             fontsize=7.3, fontweight="bold", color=KRASNYY,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#fdedec", edgecolor=KRASNYY, lw=0.8), zorder=6)

    # Позиции электродов V2, V1, V3R, V4R, V5R, V6R на контуре грудной клетки
    elektrody = [
        (0.55, 1.80, "V2", KRASNYY),
        (-0.55, 1.80, "V1", KRASNYY),
        (-1.25, 1.60, "V3R", ORANZH),
        (-1.82, 1.24, "V4R", ORANZH),
        (-2.25, 0.72, "V5R", SERYY),
        (-2.45, 0.08, "V6R", SERYY),
    ]
    for ex, ey, lbl, col in elektrody:
        ax1.scatter([ex], [ey], s=42, color=col, edgecolor="white", lw=0.9, zorder=7)
        # Вынести подпись чуть наружу
        scale = 1.20 if lbl not in ("V1", "V2") else 1.16
        ax1.text(ex * scale, ey * scale + (0.04 if ey > 1.5 else 0.0), lbl,
                 ha="center", va="center", fontsize=7.8, fontweight="bold", color=col, zorder=7)

    ax1.set_title("А. Проекция вектора в горизонтальной плоскости", fontsize=9.2, pad=6)

    # --- Правая панель: убывающий градиент элевации ST в данном наблюдении ---
    otv = ["V1", "V2", "V3R", "V4R", "V5R", "V6R"]
    # Приблизительная элевация ST в стандартном масштабе 10 мм/мВ (удвоение замеров с плёнки 5 мм/мВ)
    st_mm = [11.0, 9.5, 7.0, 3.5, 1.5, 1.0]
    cveta = [KRASNYY, KRASNYY, ORANZH, ORANZH, SERYY, SERYY]
    x = np.arange(len(otv))

    bars = ax2.bar(x, st_mm, width=0.58, color=cveta, zorder=3)
    for b, v in zip(bars, st_mm):
        lbl_v = f"~{v:.1f}".replace(".", ",")
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.35, lbl_v,
                 ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=TEMNYY)

    ax2.plot(x, st_mm, color=TEMNYY, lw=1.2, ls=":", marker="o", ms=3.5, zorder=4)
    ax2.set_xticks(x)
    ax2.set_xticklabels(otv, fontsize=8.3, fontweight="bold")
    ax2.set_ylim(0, 13.0)
    ax2.set_ylabel("Элевация ST (пересчёт к 10 мм/мВ), мм")
    ax2.grid(axis="y", color="#dfe4e6", lw=0.6, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    ax2.annotate("Максимум в V1–V2,\nмонотонный спад\nк V4R–V6R",
                 xy=(3, 3.7), xytext=(2.8, 9.0),
                 ha="center", va="center", fontsize=7.5, color=TEMNYY,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#fef9e7", edgecolor="#f5cba7", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=ORANZH, lw=1.0))

    ax2.set_title("Б. Градиент элевации ST по грудным отведениям", fontsize=9.2, pad=6)

    fig.tight_layout(w_pad=1.0)
    fig.savefig(os.path.join(OUT_DIR, "ris2_vektor_v1_v4r.png"))
    plt.close(fig)


def ris3_sravnenie_kriteriev() -> None:
    """Чувствительность и специфичность алгоритмов диагностики ОИМ при БЛНПГ."""
    metody = [
        "Сгарбосса (1996)\nвзвешенный ≥ 3 б.\n(Meyers, 2015)",
        "Сгарбосса (1996)\nневзвешенный\n(Meyers, 2015)",
        "Смит — Сгарбосса\n(валидация Meyers,\n2015)",
        "Смит — Сгарбосса\n(деривация Smith,\n2012)",
        "BARCELONA\n(валидация Di Marco,\n2020)",
    ]
    sens = [49, 56, 80, 91, 93]
    spec = [99, 94, 99, 90, 90]

    fig, ax = plt.subplots(figsize=(7.8, 3.4))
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
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, 1.14), frameon=False, fontsize=8.0, ncol=2)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris3_sravnenie_kriteriev.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_sgarbossa_proportsiya()
    ris2_vektor_v1_v4r()
    ris3_sravnenie_kriteriev()
    print("Построены 3 иллюстрации в", OUT_DIR)

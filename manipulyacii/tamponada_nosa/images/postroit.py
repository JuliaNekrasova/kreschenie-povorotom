#!/usr/bin/env python3
"""Схемы к материалу «Передняя тампонада полости носа и интраназальный баллон».

    python3 postroit.py

1. krovosnabzhenie_i_vektor.png — сосудистые зоны перегородки (сплетение Киссельбаха
   и задние ветви) и направление введения баллона / турунды относительно дна полости носа.
2. prizhatie_i_gidravlika.png — зона пальцевого прижатия и гидравлическая схема
   жидкостного (силиконового) баллона в сравнении с воздушным ПВХ-баллоном.
3. etapy_ballona_i_marli.png — установка и извлечение однокамерного силиконового
   баллона и послойная марлевая тампонада «гармошкой» против ошибочной укладки.
4. algoritm_taktiki.png — последовательность действий на догоспитальном этапе
   по приказу ДЗМ Москвы № 535 и международным руководствам.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (
    Circle,
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
    Rectangle,
)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.edgecolor": "#95a5a6",
    "axes.labelcolor": "#1c2833",
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})

TEMNYY = "#1c2833"
SERYY = "#566573"
SVETLO_SERYY = "#d5dbdb"
KRASNYY = "#a93226"
KRASNYY_SV = "#f6e7e5"
SINIY = "#2471a3"
SINIY_SV = "#e4eef6"
ZELENYY = "#1e8449"
ZELENYY_SV = "#e9f5ec"
ORANZH = "#b9770e"
ORANZH_SV = "#f9efe3"
FON = "#f4f6f7"
SLIZ = "#f5d6d0"
SLIZ_KANT = "#c9968d"
KOST = "#e5e7e9"
KOST_KANT = "#7f8c8d"
VODA = "#5dade2"
VODA_KANT = "#2471a3"
SILIKON = "#d6eaf8"
MARLYA = "#fcf3cf"
MARLYA_KANT = "#b7950b"


def strelka(ax, xy_ot, xy_do, tsvet=SERYY, tolshchina=1.3, mut=12, stil="-|>", rad=0.0):
    ax.add_patch(
        FancyArrowPatch(
            xy_ot,
            xy_do,
            arrowstyle=stil,
            mutation_scale=mut,
            linewidth=tolshchina,
            color=tsvet,
            connectionstyle=f"arc3,rad={rad}",
            zorder=8,
            shrinkA=0,
            shrinkB=0,
        )
    )


def blok(ax, x, y, w, h, tekst, fon=FON, kant=TEMNYY, tsvet=TEMNYY, fs=7.6, bold=False, ha="center"):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.010,rounding_size=0.016",
            facecolor=fon,
            edgecolor=kant,
            linewidth=1.1,
            zorder=4,
        )
    )
    tx = x + w / 2 if ha == "center" else x + 0.022
    ax.text(
        tx,
        y + h / 2,
        tekst,
        fontsize=fs,
        color=tsvet,
        fontweight="bold" if bold else "normal",
        ha=ha,
        va="center",
        linespacing=1.28,
        zorder=5,
    )


# ---------------------------------------------------------------------------
# 1. Кровоснабжение перегородки и вектор введения
# ---------------------------------------------------------------------------
def ris1_krovosnabzhenie_i_vektor():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.9), gridspec_kw={"wspace": 0.12})

    # === ЛЕВАЯ ПАНЕЛЬ ===
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    ax1.axis("off")
    ax1.set_title("А. Сосудистые зоны перегородки носа", fontsize=9.8, fontweight="bold", color=TEMNYY, pad=8)

    septum = Polygon(
        [(0.13, 0.27), (0.84, 0.27), (0.90, 0.37), (0.76, 0.59), (0.62, 0.80), (0.27, 0.80), (0.14, 0.65)],
        closed=True, facecolor=SLIZ, edgecolor=SLIZ_KANT, linewidth=1.4, zorder=1
    )
    ax1.add_patch(septum)

    # Твёрдое нёбо
    ax1.add_patch(Rectangle((0.14, 0.19), 0.70, 0.08, facecolor=KOST, edgecolor=KOST_KANT, linewidth=1.1, zorder=2))
    ax1.text(0.49, 0.23, "Твёрдое нёбо (дно полости носа)", fontsize=7.5, color=TEMNYY, ha="center", va="center", zorder=3)

    # Решётчатая пластинка (широкий блок, текст внутри)
    ax1.add_patch(Rectangle((0.22, 0.80), 0.46, 0.068, facecolor=KOST, edgecolor=KOST_KANT, linewidth=1.0, zorder=2))
    ax1.text(0.45, 0.834, "Решётчатая пластинка (свод)", fontsize=7.3, color=TEMNYY, ha="center", va="center", zorder=3)

    # Носоглотка
    ax1.add_patch(Rectangle((0.02, 0.19), 0.095, 0.50, facecolor="#ebf0f2", edgecolor=SVETLO_SERYY, linewidth=0.9, zorder=0))
    ax1.text(0.068, 0.44, "Носо-\nглотка", fontsize=7.2, color=SERYY, ha="center", va="center", rotation=90)

    # Зона Киссельбаха (достаточно крупный овал)
    kiss = Ellipse((0.71, 0.41), 0.23, 0.18, facecolor="#e6b0aa", edgecolor=KRASNYY, linewidth=1.8, linestyle="--", zorder=3)
    ax1.add_patch(kiss)
    ax1.text(0.71, 0.41, "Зона\nКиссельбаха\n(90–95 %)", fontsize=7.2, fontweight="bold", color=KRASNYY, ha="center", va="center", zorder=5)

    # Задняя зона
    zad = Ellipse((0.25, 0.41), 0.18, 0.19, facecolor="#d4e6f1", edgecolor=SINIY, linewidth=1.6, linestyle="--", zorder=3)
    ax1.add_patch(zad)
    ax1.text(0.25, 0.41, "Задняя\nзона\n(5–10 %)", fontsize=7.2, fontweight="bold", color=SINIY, ha="center", va="center", zorder=5)

    # Сосуды
    ax1.plot([0.46, 0.56, 0.65], [0.80, 0.62, 0.49], color=KRASNYY, lw=1.8, zorder=4)
    ax1.text(0.58, 0.71, "Передняя решётчатая\n(система ВСА)", fontsize=7.0, color=KRASNYY, ha="left", va="center")

    ax1.plot([0.16, 0.36, 0.59], [0.53, 0.49, 0.44], color=SINIY, lw=1.8, zorder=4)
    ax1.text(0.39, 0.58, "Клиновидно-нёбная\n(система НСА)", fontsize=7.0, color=SINIY, ha="center", va="center")

    ax1.plot([0.50, 0.59, 0.65], [0.27, 0.30, 0.33], color=ORANZH, lw=1.6, zorder=4)
    ax1.text(0.49, 0.31, "Большая нёбная", fontsize=6.9, color=ORANZH, ha="right", va="center")

    ax1.plot([0.84, 0.80, 0.78], [0.27, 0.32, 0.35], color=KRASNYY, lw=1.6, zorder=4)
    ax1.text(0.86, 0.31, "Верхняя\nгубная", fontsize=6.9, color=KRASNYY, ha="left", va="center")

    ax1.text(
        0.50, 0.08,
        "Передние кровотечения (зона Киссельбаха) доступны прижатию\n"
        "и передней тампонаде. Задние стекают по задней стенке глотки\n"
        "мимо переднего тампона.",
        fontsize=7.1, color=SERYY, ha="center", va="center", linespacing=1.28
    )

    # === ПРАВАЯ ПАНЕЛЬ ===
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis("off")
    ax2.set_title("Б. Направление введения баллона и турунды", fontsize=9.8, fontweight="bold", color=TEMNYY, pad=8)

    polost = Polygon(
        [(0.13, 0.27), (0.84, 0.27), (0.90, 0.36), (0.76, 0.59), (0.62, 0.80), (0.27, 0.80), (0.13, 0.65)],
        closed=True, facecolor="#fdf2f0", edgecolor=SLIZ_KANT, linewidth=1.3, zorder=1
    )
    ax2.add_patch(polost)

    ax2.add_patch(Rectangle((0.14, 0.19), 0.70, 0.08, facecolor=KOST, edgecolor=KOST_KANT, linewidth=1.1, zorder=2))
    ax2.text(0.49, 0.23, "Дно полости носа (параллельно твёрдому нёбу)", fontsize=7.3, color=TEMNYY, ha="center", va="center", zorder=3)

    ax2.add_patch(Rectangle((0.22, 0.80), 0.46, 0.068, facecolor=KOST, edgecolor=KOST_KANT, linewidth=1.0, zorder=2))
    ax2.text(0.45, 0.834, "Свод (решётчатая пластинка)", fontsize=7.3, color=KRASNYY, ha="center", va="center", zorder=3)

    # Нижняя раковина / гребень
    ax2.add_patch(Ellipse((0.55, 0.47), 0.28, 0.11, facecolor="#f1c5bd", edgecolor=SLIZ_KANT, linewidth=1.0, zorder=2))
    ax2.text(0.55, 0.47, "Нижняя раковина /\nгребень перегородки", fontsize=6.7, color=TEMNYY, ha="center", va="center", zorder=3)

    # Хоана
    ax2.plot([0.15, 0.15], [0.27, 0.65], color=SINIY, lw=1.3, linestyle=":", zorder=3)
    ax2.text(0.065, 0.46, "Хоана →\nносоглотка", fontsize=7.0, color=SINIY, ha="center", va="center")

    # ВЕРНЫЙ вектор
    strelka(ax2, (0.96, 0.32), (0.24, 0.32), tsvet=ZELENYY, tolshchina=2.8, mut=15)
    ax2.add_patch(FancyBboxPatch((0.25, 0.345), 0.50, 0.055, boxstyle="round,pad=0.005,rounding_size=0.01",
                                 facecolor=ZELENYY_SV, edgecolor=ZELENYY, lw=0.9, zorder=6))
    ax2.text(0.50, 0.372, "ВЕРНО: горизонтально по дну", fontsize=7.3, fontweight="bold", color=ZELENYY, ha="center", va="center", zorder=7)

    # ОШИБОЧНЫЙ вектор — стрелка правее/выше, плашка слева от неё, без наложения
    strelka(ax2, (0.93, 0.38), (0.61, 0.76), tsvet=KRASNYY, tolshchina=2.3, mut=14)
    ax2.add_patch(FancyBboxPatch((0.15, 0.60), 0.39, 0.145, boxstyle="round,pad=0.008,rounding_size=0.014",
                                 facecolor=KRASNYY_SV, edgecolor=KRASNYY, lw=0.9, zorder=6))
    ax2.text(0.345, 0.672, "ОШИБКА: вверх по спинке\n(упор в раковину, боль,\nриск травмы свода)",
             fontsize=6.9, fontweight="bold", color=KRASNYY, ha="center", va="center", linespacing=1.22, zorder=7)

    # Точки провала
    ax2.plot(0.49, 0.32, "o", color=ORANZH, markersize=6.5, zorder=9)
    ax2.plot(0.15, 0.32, "o", color=SINIY, markersize=6.5, zorder=9)

    ax2.text(
        0.50, 0.08,
        "Точки «провала» при горизонтальном ходе:\n"
        "• оранжевая точка — прохождение гребня / переднего конца нижней раковины;\n"
        "• синяя точка — выход через хоану в носоглотку.",
        fontsize=7.1, color=SERYY, ha="center", va="center", linespacing=1.28
    )

    fig.savefig("krovosnabzhenie_i_vektor.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 2. Пальцевое прижатие и гидравлика баллона
# ---------------------------------------------------------------------------
def ris2_prizhatie_i_gidravlika():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.9), gridspec_kw={"wspace": 0.10})

    # === ЛЕВАЯ ПАНЕЛЬ ===
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    ax1.axis("off")
    ax1.set_title("А. Пальцевое прижатие крыльев носа (первая линия)", fontsize=9.6, fontweight="bold", color=TEMNYY, pad=8)

    kost_nosa = Polygon(
        [(0.24, 0.87), (0.41, 0.87), (0.53, 0.60), (0.32, 0.60)],
        closed=True, facecolor=KOST, edgecolor=KOST_KANT, lw=1.3, zorder=2
    )
    ax1.add_patch(kost_nosa)
    ax1.text(0.38, 0.73, "Костная\nспинка\n(не сжимать)", fontsize=7.2, color=SERYY, ha="center", va="center", zorder=3)

    hryashch = Polygon(
        [(0.32, 0.60), (0.53, 0.60), (0.64, 0.36), (0.51, 0.31), (0.28, 0.33)],
        closed=True, facecolor="#fadbd8", edgecolor=KRASNYY, lw=1.6, zorder=2
    )
    ax1.add_patch(hryashch)
    ax1.text(0.45, 0.45, "Мягкие крылья\n(нижняя треть:\nзона Киссельбаха)", fontsize=7.1, fontweight="bold", color=KRASNYY, ha="center", va="center", zorder=3)

    strelka(ax1, (0.11, 0.45), (0.27, 0.45), tsvet=ZELENYY, tolshchina=2.6, mut=14)
    strelka(ax1, (0.81, 0.45), (0.65, 0.45), tsvet=ZELENYY, tolshchina=2.6, mut=14)
    ax1.text(0.14, 0.52, "Плотное\nсжатие", fontsize=7.1, fontweight="bold", color=ZELENYY, ha="center")
    ax1.text(0.79, 0.52, "к пере-\nгородке", fontsize=7.1, fontweight="bold", color=ZELENYY, ha="center")

    ax1.text(0.77, 0.74, "Ошибка: сжатие\nпереносицы не\nперекрывает\nсплетение", fontsize=7.0, color=KRASNYY, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.35", facecolor=KRASNYY_SV, edgecolor=KRASNYY, lw=0.9))
    strelka(ax1, (0.60, 0.74), (0.48, 0.74), tsvet=KRASNYY, tolshchina=1.4, mut=10)

    blok(
        ax1, 0.03, 0.03, 0.94, 0.23,
        "Положение: сидя, корпус и голова наклонены вперёд\n"
        "(кровь сплёвывается, а не проглатывается).\n"
        "Длительность: непрерывно ≥ 5 мин (AAO-HNS, 2020),\n"
        "на догоспитальном этапе 10–15 мин без преждевременных\n"
        "проверок, срывающих первичный сгусток.",
        fon=ZELENYY_SV, kant=ZELENYY, tsvet=TEMNYY, fs=7.0
    )

    # === ПРАВАЯ ПАНЕЛЬ ===
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis("off")
    ax2.set_title("Б. Гидравлика: вода (силикон) против воздуха (ПВХ)", fontsize=9.6, fontweight="bold", color=TEMNYY, pad=8)

    # Верхний блок — силиконовый
    ax2.add_patch(FancyBboxPatch((0.02, 0.52), 0.96, 0.44, boxstyle="round,pad=0.012,rounding_size=0.02",
                                 facecolor=SINIY_SV, edgecolor=SINIY, lw=1.2, zorder=1))
    ax2.text(0.045, 0.92, "Однокамерный силиконовый баллон (стерильная вода, ≤ 15 мл)", fontsize=7.15, fontweight="bold", color=SINIY, ha="left", va="center")

    ax2.add_patch(Rectangle((0.05, 0.82), 0.28, 0.034, facecolor=KOST, edgecolor=KOST_KANT, lw=0.9, zorder=2))
    ax2.add_patch(Rectangle((0.05, 0.63), 0.28, 0.034, facecolor=KOST, edgecolor=KOST_KANT, lw=0.9, zorder=2))
    ax2.add_patch(FancyBboxPatch((0.07, 0.672), 0.24, 0.138, boxstyle="round,pad=0.004,rounding_size=0.035",
                                 facecolor=VODA, edgecolor=VODA_KANT, lw=1.4, zorder=3))
    ax2.text(0.19, 0.741, "Вода\n(несжимаема)", fontsize=6.9, fontweight="bold", color="white", ha="center", va="center", zorder=4)

    ax2.plot([0.31, 0.46], [0.741, 0.741], color=VODA_KANT, lw=2.4, zorder=3)
    ax2.add_patch(Rectangle((0.365, 0.71), 0.045, 0.062, facecolor=TEMNYY, edgecolor=TEMNYY, zorder=4))
    ax2.text(0.388, 0.675, "зажим", fontsize=6.4, color=TEMNYY, ha="center")
    ax2.add_patch(Rectangle((0.46, 0.713), 0.095, 0.056, facecolor="white", edgecolor=SINIY, lw=1.1, zorder=3))
    ax2.text(0.508, 0.741, "шприц", fontsize=6.5, color=SINIY, ha="center", va="center", zorder=4)

    ax2.text(
        0.58, 0.745,
        "• Силикон газопроницаем:\n"
        "  воздух уходит за часы.\n"
        "• NaCl 0,9 % способен дать\n"
        "  кристаллы в канале.\n"
        "• Нет контрольной манжеты:\n"
        "  упор ощущается поршнем.",
        fontsize=6.6, color=TEMNYY, ha="left", va="center", linespacing=1.24
    )
    ax2.text(0.045, 0.56, "Контрольная манжета на воде при упоре в кость забирала бы объём наружу.",
             fontsize=6.25, color=SERYY, style="italic", ha="left", va="center")

    # Нижний блок — ПВХ
    ax2.add_patch(FancyBboxPatch((0.02, 0.03), 0.96, 0.44, boxstyle="round,pad=0.012,rounding_size=0.02",
                                 facecolor=ORANZH_SV, edgecolor=ORANZH, lw=1.2, zorder=1))
    ax2.text(0.045, 0.43, "ПВХ-баллон с сеткой КМЦ (воздух, с контрольной манжетой)", fontsize=7.15, fontweight="bold", color=ORANZH, ha="left", va="center")

    ax2.add_patch(Rectangle((0.05, 0.33), 0.28, 0.034, facecolor=KOST, edgecolor=KOST_KANT, lw=0.9, zorder=2))
    ax2.add_patch(Rectangle((0.05, 0.14), 0.28, 0.034, facecolor=KOST, edgecolor=KOST_KANT, lw=0.9, zorder=2))
    ax2.add_patch(FancyBboxPatch((0.07, 0.182), 0.24, 0.138, boxstyle="round,pad=0.004,rounding_size=0.035",
                                 facecolor="#fdebd0", edgecolor=ORANZH, lw=1.4, linestyle="--", zorder=3))
    ax2.text(0.19, 0.251, "Воздух +\nгель КМЦ", fontsize=6.9, fontweight="bold", color=ORANZH, ha="center", va="center", zorder=4)

    ax2.plot([0.31, 0.42], [0.251, 0.251], color=ORANZH, lw=2.2, zorder=3)
    ax2.add_patch(Ellipse((0.47, 0.251), 0.095, 0.062, facecolor="#fdebd0", edgecolor=ORANZH, lw=1.3, zorder=3))
    ax2.text(0.47, 0.18, "контрольный\nбаллончик", fontsize=6.3, color=ORANZH, ha="center", va="center")

    ax2.text(
        0.58, 0.255,
        "• Воздух сжимаем — упор\n"
        "  поршнем не ощущается.\n"
        "• Контрольный баллончик\n"
        "  показывает упругость.\n"
        "• Сетку КМЦ смачивают\n"
        "  только стерильной водой.",
        fontsize=6.6, color=TEMNYY, ha="left", va="center", linespacing=1.24
    )
    ax2.text(0.045, 0.07, "Наружный гель КМЦ уменьшает боль и вероятность срыва сгустка при удалении.",
             fontsize=6.25, color=SERYY, style="italic", ha="left", va="center")

    fig.savefig("prizhatie_i_gidravlika.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3. Этапы постановки баллона и марлевой тампонады
# ---------------------------------------------------------------------------
def ris3_etapy_ballona_i_marli():
    fig, axes = plt.subplots(2, 2, figsize=(11.4, 6.4), gridspec_kw={"wspace": 0.08, "hspace": 0.22})
    (ax1, ax2), (ax3, ax4) = axes

    for ax in (ax1, ax2, ax3, ax4):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    # --- 1. Силиконовый баллон ---
    ax1.set_title("1. Силиконовый баллон: введение и заполнение", fontsize=9.1, fontweight="bold", color=TEMNYY, pad=6)
    ax1.add_patch(Rectangle((0.05, 0.34), 0.64, 0.065, facecolor=KOST, edgecolor=KOST_KANT, lw=1.0))
    ax1.add_patch(Rectangle((0.05, 0.695), 0.64, 0.065, facecolor=KOST, edgecolor=KOST_KANT, lw=1.0))
    ax1.add_patch(Rectangle((0.05, 0.405), 0.64, 0.29, facecolor="#fdf2f0", edgecolor="none"))
    ax1.add_patch(FancyBboxPatch((0.15, 0.42), 0.45, 0.26, boxstyle="round,pad=0.005,rounding_size=0.065",
                                 facecolor=SILIKON, edgecolor=SINIY, lw=1.8, zorder=3))
    ax1.text(0.375, 0.55, "Стерильная вода\n5–10 мл до упора\n(макс. по инстр. 15 мл)", fontsize=7.2, fontweight="bold", color=SINIY, ha="center", va="center", zorder=4)
    ax1.plot([0.60, 0.89], [0.55, 0.44], color=SINIY, lw=2.4, zorder=4)
    # Прокладка у крыла носа
    ax1.add_patch(Rectangle((0.68, 0.465), 0.055, 0.095, facecolor=ZELENYY_SV, edgecolor=ZELENYY, lw=1.1, zorder=5))
    ax1.text(0.71, 0.64, "прокладка\nу крыла", fontsize=6.4, color=ZELENYY, ha="center", va="center")
    # Зажим
    ax1.add_patch(Rectangle((0.79, 0.45), 0.055, 0.052, facecolor=TEMNYY, zorder=5))
    ax1.text(0.84, 0.55, "зажим", fontsize=6.6, color=TEMNYY, ha="center")
    ax1.text(0.375, 0.85, "Равномерное прижатие без перераздувания", fontsize=7.1, color=TEMNYY, ha="center",
             bbox=dict(boxstyle="round,pad=0.25", facecolor=SINIY_SV, edgecolor=SINIY, lw=0.8))
    ax1.text(0.48, 0.17,
             "Скрученная складка подаётся по 1 см у входа в ноздрю.\n"
             "Трубка фиксируется на щеке через марлевую прокладку\n"
             "без натяжения на край крыла носа.",
             fontsize=7.0, color=SERYY, ha="center", va="center", linespacing=1.28)

    # --- 2. Контроль глотки и извлечение ---
    ax2.set_title("2. Контроль глотки и безопасное извлечение", fontsize=9.1, fontweight="bold", color=TEMNYY, pad=6)
    blok(ax2, 0.02, 0.62, 0.96, 0.31,
         "Осмотр ротоглотки с фонарём после установки:\n"
         "• Чистая задняя стенка → передняя тампонада удерживает источник.\n"
         "• Алая кровь по стенке → заднее кровотечение или неполный\n"
         "  гемостаз → показание к медицинской эвакуации.",
         fon=FON, kant=SINIY, tsvet=TEMNYY, fs=6.9, ha="left")
    blok(ax2, 0.02, 0.14, 0.96, 0.42,
         "Извлечение силиконового баллона (после гемостаза, ~1 ч):\n"
         "1. Открытие зажима и ожидание полного слива воды\n"
         "   (в стационаре — активная аспирация шприцем).\n"
         "2. Проверка спадения баллона и отсутствия сопротивления.\n"
         "3. Плавное извлечение вперёд и слегка вниз вдоль верхней губы.\n"
         "4. В течение 24–48 ч исключаются сморкание, удаление корочек,\n"
         "   баня и горячий душ.",
         fon=ZELENYY_SV, kant=ZELENYY, tsvet=TEMNYY, fs=6.8, ha="left")
    ax2.text(0.50, 0.055, "Извлечение не полностью сдутого баллона травмирует слизистую и срывает тромб.",
             fontsize=6.9, color=KRASNYY, fontweight="bold", ha="center", va="center")

    # --- 3. Марлевая тампонада «гармошкой» ---
    ax3.set_title("3. Марлевая тампонада: укладка «гармошкой» (верно)", fontsize=9.1, fontweight="bold", color=ZELENYY, pad=6)
    ax3.add_patch(Rectangle((0.11, 0.28), 0.56, 0.065, facecolor=KOST, edgecolor=KOST_KANT, lw=1.0))
    ax3.add_patch(Rectangle((0.11, 0.715), 0.56, 0.065, facecolor=KOST, edgecolor=KOST_KANT, lw=1.0))
    ax3.add_patch(Rectangle((0.11, 0.345), 0.56, 0.37, facecolor="#fdf2f0", edgecolor="none"))
    y_layers = [0.365, 0.435, 0.505, 0.575, 0.645]
    for i, yl in enumerate(y_layers):
        ax3.add_patch(FancyBboxPatch((0.17, yl), 0.46, 0.052, boxstyle="round,pad=0.002,rounding_size=0.018",
                                     facecolor=MARLYA, edgecolor=MARLYA_KANT, lw=1.1, zorder=3))
        if i < len(y_layers) - 1:
            x_bend = 0.17 if i % 2 == 0 else 0.63
            ax3.plot([x_bend, x_bend], [yl + 0.026, y_layers[i + 1] + 0.026], color=MARLYA_KANT, lw=1.4, zorder=4)
    ax3.plot([0.63, 0.74], [0.39, 0.38], color=MARLYA_KANT, lw=2.0, zorder=4)
    ax3.plot([0.63, 0.74], [0.67, 0.64], color=MARLYA_KANT, lw=2.0, zorder=4)
    ax3.text(0.87, 0.52, "Оба конца\nтурунды\nснаружи\n(нет риска\nаспирации)", fontsize=6.9, fontweight="bold", color=ZELENYY, ha="center", va="center")
    strelka(ax3, (0.14, 0.37), (0.14, 0.67), tsvet=ZELENYY, tolshchina=1.8, mut=11)
    ax3.text(0.055, 0.52, "снизу\nвверх", fontsize=6.7, color=ZELENYY, ha="center", va="center")
    ax3.text(0.48, 0.13,
             "Слои прижимаются пинцетом от дна к своду на глубину 5–7 см.\n"
             "Сверху накладывается пращевидная повязка.",
             fontsize=7.0, color=SERYY, ha="center", va="center", linespacing=1.28)

    # --- 4. Ошибочная пробка ---
    ax4.set_title("4. Ошибка: комок ваты или марли у входа в ноздрю", fontsize=9.1, fontweight="bold", color=KRASNYY, pad=6)
    ax4.add_patch(Rectangle((0.08, 0.28), 0.72, 0.065, facecolor=KOST, edgecolor=KOST_KANT, lw=1.0))
    ax4.add_patch(Rectangle((0.08, 0.715), 0.72, 0.065, facecolor=KOST, edgecolor=KOST_KANT, lw=1.0))
    ax4.add_patch(Rectangle((0.08, 0.345), 0.72, 0.37, facecolor="#fdf2f0", edgecolor="none"))
    ax4.add_patch(Ellipse((0.72, 0.53), 0.14, 0.30, facecolor=MARLYA, edgecolor=KRASNYY, lw=1.5, zorder=4))
    ax4.text(0.72, 0.53, "пробка", fontsize=7.0, fontweight="bold", color=KRASNYY, ha="center", va="center", zorder=5)
    ax4.add_patch(Circle((0.47, 0.47), 0.042, facecolor=KRASNYY, edgecolor="none", zorder=3))
    strelka(ax4, (0.43, 0.47), (0.12, 0.39), tsvet=KRASNYY, tolshchina=2.4, mut=13, rad=0.14)
    strelka(ax4, (0.12, 0.39), (0.12, 0.15), tsvet=KRASNYY, tolshchina=2.4, mut=13)
    ax4.text(0.36, 0.60, "Источник не прижат;\nснаружи ноздря сухая", fontsize=7.1, fontweight="bold", color=KRASNYY, ha="center", va="center")
    ax4.text(0.24, 0.13,
             "Скрытое кровотечение в глотку и желудок:\n"
             "рвота «кофейной гущей», аспирация, гиповолемия",
             fontsize=7.0, color=KRASNYY, ha="left", va="center", linespacing=1.28)

    fig.savefig("etapy_ballona_i_marli.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 4. Алгоритм догоспитальной тактики
# ---------------------------------------------------------------------------
def ris4_algoritm_taktiki():
    fig, ax = plt.subplots(figsize=(10.6, 6.5))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.50, 0.968, "Последовательность действий при носовом кровотечении на догоспитальном этапе",
            fontsize=10.2, fontweight="bold", color=TEMNYY, ha="center", va="center")

    # Шаг 1
    blok(ax, 0.08, 0.835, 0.84, 0.095,
         "1. Первичная оценка (ABC): проходимость дыхательных путей, ЧСС, АД, SpO₂, бледность, ортостаз.\n"
         "Оценка скрытой кровопотери (глотание крови, рвота), антикоагулянтов/антиагрегантов и травмы черепа.",
         fon=SINIY_SV, kant=SINIY, fs=7.6)

    # Две стрелки-развилки (без лишней центральной)
    strelka(ax, (0.34, 0.835), (0.24, 0.775), tsvet=KRASNYY, tolshchina=1.6)
    strelka(ax, (0.66, 0.835), (0.76, 0.775), tsvet=TEMNYY, tolshchina=1.6)

    # Левая ветка — нестабильность / перелом основания черепа
    blok(ax, 0.02, 0.65, 0.45, 0.12,
         "Признаки шока, профузное кровотечение\n"
         "или подозрение на перелом основания черепа",
         fon=KRASNYY_SV, kant=KRASNYY, tsvet=KRASNYY, bold=True, fs=7.6)

    # Правая ветка — стабильный пациент
    blok(ax, 0.53, 0.65, 0.45, 0.12,
         "2. Стабильный пациент: положение сидя с наклоном\n"
         "вперёд, удаление сгустков, непрерывное прижатие\n"
         "мягких крыльев 5–15 мин + холод на переносицу",
         fon=FON, kant=TEMNYY, fs=7.4)

    strelka(ax, (0.245, 0.65), (0.245, 0.585), tsvet=KRASNYY, tolshchina=1.6)
    blok(ax, 0.02, 0.425, 0.45, 0.155,
         "Венозный доступ (≥ 18G), инфузия, санация ВДП,\n"
         "терапия по строке «Геморрагический шок» (приказ № 535).\n"
         "При подозрении на перелом основания черепа жёсткий\n"
         "баллон в нос не вводится — немедленная эвакуация.",
         fon=KRASNYY_SV, kant=KRASNYY, tsvet=TEMNYY, fs=7.1)

    strelka(ax, (0.755, 0.65), (0.755, 0.585), tsvet=TEMNYY, tolshchina=1.6)
    blok(ax, 0.53, 0.455, 0.45, 0.125,
         "3. Кровотечение продолжается:\n"
         "Передняя тампонада — силиконовый баллон (вода до упора,\n"
         "≤ 15 мл) или турунда «гармошкой» + этамзилат 250–500 мг\n"
         "в/в или в/м + холод (строка R04.0 приказа № 535)",
         fon=ORANZH_SV, kant=ORANZH, tsvet=TEMNYY, fs=7.1)

    strelka(ax, (0.755, 0.455), (0.755, 0.395), tsvet=TEMNYY, tolshchina=1.6)
    blok(ax, 0.53, 0.295, 0.45, 0.095,
         "4. Осмотр задней стенки глотки с фонарём\n"
         "+ повторные АД и ЧСС через 10–15 мин",
         fon=SINIY_SV, kant=SINIY, bold=True, fs=7.3)

    strelka(ax, (0.64, 0.295), (0.26, 0.225), tsvet=KRASNYY, tolshchina=1.6)
    strelka(ax, (0.86, 0.295), (0.76, 0.225), tsvet=ZELENYY, tolshchina=1.6)

    blok(ax, 0.02, 0.03, 0.47, 0.19,
         "МЕДИЦИНСКАЯ ЭВАКУАЦИЯ В ЛОР-СТАЦИОНАР:\n"
         "• кровотечение продолжается или стекает по глотке (заднее);\n"
         "• двусторонняя тампонада, нестабильная гемодинамика;\n"
         "• антикоагулянты / коагулопатии с рецидивом, массивная\n"
         "  скрытая кровопотеря, подозрение на травму лица/черепа.\n"
         "При отказе взрослого — активный аудиоконтроль.",
         fon=KRASNYY_SV, kant=KRASNYY, tsvet=TEMNYY, fs=6.9, ha="left")

    blok(ax, 0.52, 0.03, 0.46, 0.19,
         "ОСТАНОВИВШЕЕСЯ ПЕРЕДНЕЕ КРОВОТЕЧЕНИЕ (низкий риск):\n"
         "• глотка чистая, АД и ЧСС стабильны, нет коагулопатии;\n"
         "• при оставлении с баллоном — инструкция по сливу воды\n"
         "  и извлечению (~1 ч), исключение сморкания на 24–48 ч;\n"
         "• рекомендация обращения в поликлинику (строка R04.0);\n"
         "• признаки показаний к повторному вызову «103».",
         fon=ZELENYY_SV, kant=ZELENYY, tsvet=TEMNYY, fs=6.9, ha="left")

    fig.savefig("algoritm_taktiki.png")
    plt.close(fig)


if __name__ == "__main__":
    ris1_krovosnabzhenie_i_vektor()
    ris2_prizhatie_i_gidravlika()
    ris3_etapy_ballona_i_marli()
    ris4_algoritm_taktiki()
    print("Готово: перестроены 4 схемы.")

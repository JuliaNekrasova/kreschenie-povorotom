#!/usr/bin/env python3
"""Иллюстрации к чек-листу «Острая боль в животе у пожилых пациентов».

    python postroit.py

Строит две схемы (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_karta_zon_pozhilye.png — семизонная топографическая карта
     причин острой боли в животе у пациентов старше 65 лет (сосудистые
     катастрофы, хирургическая патология, внебрюшные и стенные причины).
  2. ris2_struktura_i_oshibki.png — эпидемиологические и диагностические
     характеристики острой боли в животе в пожилом возрасте по данным
     когортных исследований (Bugliosi 1990, Marston 1992, Marco 1998,
     Laurell 2006, Dahlstrand 2014, WSES AMI 2022, SHR 2024).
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
    "font.size": 8.4,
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
KRASNYY = "#a93226"
SVETLO_KRASNYY = "#fdedec"
ORANZH = "#ca6f1e"
SVETLO_ORANZH = "#fef5e7"
FIOLET = "#6c3483"
SERYY = "#566573"


def draw_zone(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    header_bg: str,
    items: list[tuple[str, str]],
) -> None:
    """Рисует карточку анатомической зоны живота с цветовой маркировкой угроз."""
    card = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.14",
        facecolor="#fbfcfd", edgecolor="#aeb6bf", linewidth=1.0,
    )
    ax.add_patch(card)

    hh = 0.54
    hdr = FancyBboxPatch(
        (x + 0.04, y + h - hh - 0.04), w - 0.08, hh,
        boxstyle="round,pad=0.01,rounding_size=0.10",
        facecolor=header_bg, edgecolor="none",
    )
    ax.add_patch(hdr)
    ax.text(x + w / 2, y + h - hh / 2 - 0.04, title,
            ha="center", va="center", fontsize=7.8, fontweight="bold", color="white")

    cur_y = y + h - hh - 0.22
    line_step = (h - hh - 0.26) / max(len(items), 1)
    for tag, text in items:
        if tag == "red":
            col, bullet, weight = KRASNYY, "■", "bold"
        elif tag == "org":
            col, bullet, weight = ORANZH, "▲", "bold"
        elif tag == "blue":
            col, bullet, weight = SINIY, "●", "normal"
        else:
            col, bullet, weight = FIOLET, "◆", "normal"
        ax.text(x + 0.14, cur_y, bullet, ha="left", va="top", fontsize=6.5, color=col)
        ax.text(x + 0.34, cur_y + 0.02, text, ha="left", va="top",
                fontsize=6.7, color=col if weight == "bold" else TEMNYY,
                fontweight=weight, linespacing=1.12)
        cur_y -= line_step


def ris1_karta_zon_pozhilye() -> None:
    """Семизонная карта причин острой боли в животе у пациентов старше 65 лет."""
    fig, ax = plt.subplots(figsize=(10.8, 7.6))
    ax.set_xlim(0, 14.1)
    ax.set_ylim(-0.68, 9.05)
    ax.axis("off")

    ax.text(7.05, 8.95, "Топографическая карта причин острой боли в животе у пациентов старше 65 лет",
            ha="center", va="top", fontsize=10.5, fontweight="bold", color=TEMNYY)
    ax.text(7.05, 8.58, "Вид спереди (правая сторона пациента слева) · цветом обозначен класс клинической угрозы",
            ha="center", va="top", fontsize=8.0, color=SERYY)

    w_col = 4.42
    xs = [0.15, 4.84, 9.53]

    # Верхний ряд
    y_top, h_top = 5.60, 2.68
    draw_zone(ax, xs[0], y_top, w_col, h_top, "ПРАВОЕ ПОДРЕБЕРЬЕ (RUQ)", "#2c3e50", [
        ("org", "Острый холецистит, холангит"),
        ("org", "Перфорация жёлчного пузыря"),
        ("red", "Нижний ИМ (атипичная боль)"),
        ("blue", "Ретроцекальный аппендицит"),
        ("blue", "Опухоль или абсцесс печени"),
        ("vio", "Нижнедолевая пневмония, ТЭЛА"),
        ("vio", "Почечная колика, пиелонефрит"),
    ])
    draw_zone(ax, xs[1], y_top, w_col, h_top, "ЭПИГАСТРИЙ", "#2c3e50", [
        ("red", "Нижний ИМ (ЭКГ обязательна)"),
        ("red", "Разрыв или расслоение АБА"),
        ("org", "Перфоративная язва (стёртая)"),
        ("org", "Острый панкреатит (тяж. прогноз)"),
        ("blue", "Язвенная болезнь, ЖКК"),
        ("blue", "Опухоль желудка, гастрит"),
        ("vio", "ДКА, ГГС (глюкометрия)"),
    ])
    draw_zone(ax, xs[2], y_top, w_col, h_top, "ЛЕВОЕ ПОДРЕБЕРЬЕ (LUQ)", "#2c3e50", [
        ("red", "Инфаркт или разрыв селезёнки (ФП)"),
        ("red", "Разрыв АБА (отдача в бок/спину)"),
        ("org", "Острый панкреатит"),
        ("blue", "Дивертикулит селезёночного угла"),
        ("vio", "Нижнедолевая пневмония, ТЭЛА"),
        ("vio", "Пиелонефрит, почечная колика"),
        ("vio", "Опоясывающий герпес (до сыпи)"),
    ])

    # Средний ряд
    y_mid, h_mid = 2.68, 2.68
    draw_zone(ax, xs[0], y_mid, w_col, h_mid, "ПРАВАЯ ПОДВЗДОШНАЯ (RIF)", "#2c3e50", [
        ("red", "Ущемлённая бедренная / пах. грыжа"),
        ("red", "Гематома прямой мышцы (антикоаг.)"),
        ("org", "Аппендицит (перфорация до 50 %)"),
        ("org", "Перфорация опухоли слепой кишки"),
        ("org", "Заворот слепой кишки"),
        ("blue", "Ишемический колит, дивертикулит"),
        ("vio", "Мочеточниковый камень / маска АБА"),
    ])
    draw_zone(ax, xs[1], y_mid, w_col, h_mid, "ЦЕНТРАЛЬНАЯ / ДИФФУЗНАЯ", KRASNYY, [
        ("red", "Острая мезентериальная ишемия (ФП)"),
        ("red", "Разрыв аневризмы брюшной аорты"),
        ("org", "Острая кишечная непроходимость"),
        ("org", "Спайки, опухоль, желчный камень"),
        ("org", "Перфорация полого органа"),
        ("blue", "Ранний аппендицит, гастроэнтерит"),
        ("vio", "ДКА, уремия, гиперкальциемия"),
    ])
    draw_zone(ax, xs[2], y_mid, w_col, h_mid, "ЛЕВАЯ ПОДВЗДОШНАЯ (LIF)", "#2c3e50", [
        ("red", "Ущемлённая бедренная / пах. грыжа"),
        ("red", "Гематома прямой мышцы (антикоаг.)"),
        ("red", "Разрыв АБА под маской колики"),
        ("org", "Дивертикулит сигмовидной кишки"),
        ("org", "Заворот сигмы, опухоль с ОКН"),
        ("org", "Ишемический колит"),
        ("vio", "Мочеточниковый камень / пиелонефрит"),
    ])

    # Нижний ряд
    y_bot, h_bot = 0.25, 2.18
    # Слева: обязательный осмотр вне живота
    left_box = FancyBboxPatch((0.15, y_bot), 3.45, h_bot,
                              boxstyle="round,pad=0.02,rounding_size=0.14",
                              facecolor=SVETLO_KRASNYY, edgecolor=KRASNYY, linewidth=1.0)
    ax.add_patch(left_box)
    ax.text(1.875, y_bot + h_bot - 0.16, "ОБЯЗАТЕЛЬНЫЙ ОСМОТР\nВНЕ ЖИВОТА", ha="center", va="top",
            fontsize=7.4, fontweight="bold", color=KRASNYY)
    ax.text(0.30, y_bot + h_bot - 0.72,
            "1. ЭКГ в 12 отведениях\n2. Глюкометрия\n3. Паховые и бедренные каналы\n4. Пульс на бедренных артериях\n5. Спина и бока (АБА, герпес)",
            ha="left", va="top", fontsize=6.7, color=TEMNYY, linespacing=1.36)

    # По центру: надлобковая область
    draw_zone(ax, 3.86, y_bot, 6.38, h_bot, "НАДЛОБКОВАЯ ОБЛАСТЬ (SUPRAPUBIC)", "#2c3e50", [
        ("org", "Острая задержка мочи (частая причина при ДГПЖ, деменции)"),
        ("org", "Осложнённый цистит, уросепсис; тазовый аппендицит"),
        ("red", "Гематома брюшной стенки (антикоагулянты; проба Карнетта)"),
        ("org", "Дивертикулит; перекрут кисты (если придатки сохранены)"),
    ])

    # Справа: лекарственный анамнез
    right_box = FancyBboxPatch((10.50, y_bot), 3.45, h_bot,
                               boxstyle="round,pad=0.02,rounding_size=0.14",
                               facecolor=SVETLO_ORANZH, edgecolor=ORANZH, linewidth=1.0)
    ax.add_patch(right_box)
    ax.text(12.225, y_bot + h_bot - 0.16, "ФАКТОРЫ РИСКА\nИ ЛЕКАРСТВА", ha="center", va="top",
            fontsize=7.4, fontweight="bold", color=ORANZH)
    ax.text(10.65, y_bot + h_bot - 0.72,
            "• ФП → ОМИ (эмболия ВБА)\n• Антикоагулянты → гематома,\n  ЖКК, забрюш. кровотечение\n• НПВС / ГКС → стёртая язва\n• β-блокаторы → нет тахикардии",
            ha="left", va="top", fontsize=6.65, color=TEMNYY, linespacing=1.34)

    # Двухстрочная легенда внизу — без наложений
    ax.text(0.25, -0.14, "■ Сосудистые катастрофы, ущемление, кровотечение, ИМ", ha="left", va="center",
            fontsize=7.3, color=KRASNYY, fontweight="bold")
    ax.text(7.35, -0.14, "▲ Острая хирургическая / урологическая патология", ha="left", va="center",
            fontsize=7.3, color=ORANZH, fontweight="bold")
    ax.text(0.25, -0.46, "● Прочая абдоминальная патология", ha="left", va="center",
            fontsize=7.3, color=SINIY, fontweight="bold")
    ax.text(7.35, -0.46, "◆ Внебрюшные и системные маски", ha="left", va="center",
            fontsize=7.3, color=FIOLET, fontweight="bold")

    fig.savefig(os.path.join(OUT_DIR, "ris1_karta_zon_pozhilye.png"))
    plt.close(fig)


def ris2_struktura_i_oshibki() -> None:
    """Двухпанельный вертикальный график: исходы у пожилых (65+) и диагностические ловушки."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.8, 6.0),
                                   gridspec_kw={"height_ratios": [1.0, 1.2], "hspace": 0.42})

    # Панель А: Исходы у пациентов старше 65 лет
    labels_a = [
        "Специфический диагноз (Laurell 2006, ≥ 80 лет)",
        "Специфический диагноз (Laurell 2006, 65–79 лет)",
        "Потребность в операции (Bugliosi 1990, > 65 лет)",
        "Потребность в операции (Marco 1998, ≥ 65 лет)",
        "Летальность в течение 2 мес. (Marco 1998, ≥ 65 лет)",
    ][::-1]
    vals_a = [78.0, 76.0, 42.0, 22.1, 5.3][::-1]
    cols_a = [SINIY, SINIY, ORANZH, ORANZH, KRASNYY][::-1]

    y_a = np.arange(len(labels_a))
    bars_a = ax1.barh(y_a, vals_a, height=0.58, color=cols_a, alpha=0.88)
    for b, v in zip(bars_a, vals_a):
        txt = f"{v:.1f} %".replace(".0", "").replace(".", ",")
        ax1.text(v + 1.5, b.get_y() + b.get_height() / 2, txt,
                 va="center", ha="left", fontsize=8.0, fontweight="bold", color=TEMNYY)
    ax1.set_yticks(y_a)
    ax1.set_yticklabels(labels_a, fontsize=8.0)
    ax1.set_xlim(0, 92)
    ax1.set_xlabel("Доля пациентов, %")
    ax1.set_title("А. Исходы острой боли в животе у пациентов старше 65 лет")
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(axis="x", color="#e5e8e8", lw=0.6)

    # Панель Б: Диагностические ловушки и летальность катастроф
    labels_b = [
        "Нет пульсирующего образования при ошибке АБА (Marston 1992)",
        "Нет осмотра паха при ОКН у умерших от грыж (SHR 2023)",
        "Не знали о бедренной грыже до ущемления (Dahlstrand 2014)",
        "Летальность при ОМИ без раннего диагноза (WSES 2022)",
        "Летальность при разрыве АБА с ошибкой диагноза (Marston 1992)",
        "Первичная ошибка диагноза при разрыве АБА (Marston 1992)",
    ][::-1]
    vals_b = [74.0, 63.0, 53.3, 50.0, 44.0, 30.0][::-1]
    cols_b = [ORANZH, SINIY, SINIY, KRASNYY, KRASNYY, ORANZH][::-1]

    y_b = np.arange(len(labels_b))
    bars_b = ax2.barh(y_b, vals_b, height=0.58, color=cols_b, alpha=0.88)
    for b, v in zip(bars_b, vals_b):
        txt = "≥ 50 %" if v == 50.0 else f"{v:.1f} %".replace(".0", "").replace(".", ",")
        ax2.text(v + 1.5, b.get_y() + b.get_height() / 2, txt,
                 va="center", ha="left", fontsize=8.0, fontweight="bold", color=TEMNYY)
    ax2.set_yticks(y_b)
    ax2.set_yticklabels(labels_b, fontsize=8.0)
    ax2.set_xlim(0, 92)
    ax2.set_xlabel("Доля случаев, %")
    ax2.set_title("Б. Диагностические ловушки и летальность сосудистых и грыжевых катастроф")
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.grid(axis="x", color="#e5e8e8", lw=0.6)

    fig.savefig(os.path.join(OUT_DIR, "ris2_struktura_i_oshibki.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_karta_zon_pozhilye()
    ris2_struktura_i_oshibki()
    print("OK:", OUT_DIR)

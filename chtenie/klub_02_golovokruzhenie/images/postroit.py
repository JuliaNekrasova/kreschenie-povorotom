#!/usr/bin/env python3
"""Схемы к журнальному клубу «Острое головокружение» (EM Cases 224 и 225).

    python3 postroit.py
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch

plt.rcParams["font.family"] = "DejaVu Sans"

INK = "#1c2833"
MUT = "#566573"
NAVY = "#2c3e50"
BLUE = "#2471a3"
BLUE_BG = "#eaf2f8"
RED = "#922b21"
RED_BG = "#fdedec"
GREEN = "#1e8449"
GREEN_BG = "#eafaf1"
AMBER = "#9a6700"
AMBER_BG = "#fef9e7"
BOX = "#f4f6f7"
BORDER = "#aab7b8"


def box(ax, x, y, w, h, title, body="", fc=BOX, ec=NAVY, title_color=INK,
        tfs=9.2, bfs=8.0, lw=1.3, r=0.08, title_y=0.72, body_y=0.30):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={r}",
        fc=fc, ec=ec, lw=lw, zorder=2))
    if body:
        ax.text(x + w / 2, y + h * title_y, title, ha="center", va="center",
                fontsize=tfs, fontweight="bold", color=title_color, linespacing=1.18, zorder=3)
        ax.text(x + w / 2, y + h * body_y, body, ha="center", va="center",
                fontsize=bfs, color=INK, linespacing=1.28, zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=tfs, fontweight="bold", color=title_color, linespacing=1.22, zorder=3)


def arrow(ax, p1, p2, color=NAVY, lw=1.5, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(
        p1, p2, arrowstyle=style, mutation_scale=12, color=color,
        lw=lw, connectionstyle=f"arc3,rad={rad}", zorder=4))


def shema_marshrut(imya="marshrut_4shaga.png"):
    """Четырёхшаговый диагностический маршрут (EM Cases 224 и 225)."""
    fig, ax = plt.subplots(figsize=(11.6, 7.2))
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(6.0, 7.42, "Четырёхшаговый маршрут при остром головокружении (EM Cases 224 и 225)",
            ha="center", va="top", fontsize=12.0, fontweight="bold", color=INK)

    # Шаг 1
    box(ax, 0.25, 5.95, 7.15, 1.05,
        "ШАГ 1. Скрининг красных флагов (центральных и системных)",
        "Витальные функции, ЭКГ, глюкоза · очаговый дефицит, 5 «D» (диплопия, дисфагия,\nдисфония, дисметрия, дистаксия / дизартрия), вертикальный нистагм в покое,\nголовная боль / боль в шее, новая потеря слуха, неспособность сидеть, стоять и идти",
        fc=BLUE_BG, ec=BLUE, title_color=NAVY, tfs=9.6, bfs=8.0, title_y=0.80, body_y=0.35)
    box(ax, 8.35, 5.95, 3.40, 1.05,
        "СТОП: центральный или\nсистемный риск",
        "Протокол ОНМК / системная причина\n(провокационные пробы не показаны)",
        fc=RED_BG, ec=RED, title_color=RED, tfs=9.3, bfs=8.0, title_y=0.71, body_y=0.25)
    arrow(ax, (7.45, 6.47), (8.30, 6.47), color=RED, lw=1.8)
    ax.text(7.87, 6.62, "есть", ha="center", va="bottom", fontsize=8.5, color=RED, fontweight="bold")

    # Переход к Шагу 2
    arrow(ax, (3.82, 5.92), (3.82, 5.38), color=NAVY, lw=1.7)
    ax.text(3.98, 5.65, "флагов нет", ha="left", va="center", fontsize=8.5, color=MUT)

    # Шаг 2
    box(ax, 0.25, 4.55, 11.50, 0.78,
        "ШАГ 2. Временной профиль и провокация (оценка в покое при неподвижной голове)",
        "Симптомы сохраняются в покое в течение часов — суток или стихают в покое и провоцируются переменой положения?",
        fc=BOX, ec=NAVY, title_color=NAVY, tfs=9.6, bfs=8.4, title_y=0.70, body_y=0.28)

    # Две ветви
    arrow(ax, (3.05, 4.52), (3.05, 3.98), color=BLUE, lw=1.7)
    arrow(ax, (8.95, 4.52), (8.95, 3.98), color=BLUE, lw=1.7)

    # Левая ветвь — постоянное
    box(ax, 0.25, 3.08, 5.55, 0.85,
        "ПОСТОЯННОЕ (острый вестибулярный синдром)",
        "Длится часы — сутки, сохраняется в покое при неподвижной голове\nШаг 3: оценить нистагм в покое (спонтанный или при взгляде на 30°)",
        fc=BLUE_BG, ec=BLUE, title_color=NAVY, tfs=9.2, bfs=8.0, title_y=0.72, body_y=0.28)

    # Правая ветвь — эпизодическое
    box(ax, 6.20, 3.08, 5.55, 0.85,
        "ЭПИЗОДИЧЕСКОЕ (стихает в покое)",
        "Короткие приступы (< 2 мин) на поворот в постели или укладывание\nШаг 3: проба Дикса — Холлпайка (при отрицательной — roll-тест)",
        fc=BLUE_BG, ec=BLUE, title_color=NAVY, tfs=9.2, bfs=8.0, title_y=0.72, body_y=0.28)

    # Развилка под постоянным (нистагм +/-)
    arrow(ax, (1.95, 3.05), (1.95, 2.50), color=NAVY, lw=1.6)
    arrow(ax, (4.78, 3.05), (4.78, 2.50), color=AMBER, lw=1.6)
    ax.text(1.82, 2.78, "нистагм есть", ha="right", va="center", fontsize=8.3, color=NAVY, fontweight="bold")
    ax.text(4.90, 2.78, "нистагма нет", ha="left", va="center", fontsize=8.3, color=AMBER, fontweight="bold")

    box(ax, 0.25, 1.82, 3.40, 0.64,
        "HINTS+ (4 компонента)",
        "Применим только при нистагме в покое",
        fc="#ffffff", ec=NAVY, title_color=NAVY, tfs=9.0, bfs=7.8, title_y=0.68, body_y=0.26)
    box(ax, 3.85, 0.38, 1.95, 2.08,
        "ПАУЗА:\nHINTS+ не\nприменим",
        "Расширить поиск:\nмигрень, токсикоз,\nсистемные причины,\nпоходка, КТ/МРТ\nпо показаниям",
        fc=AMBER_BG, ec=AMBER, title_color=AMBER, tfs=8.8, bfs=7.7, title_y=0.77, body_y=0.31)

    # Исходы HINTS+
    arrow(ax, (1.08, 1.79), (1.08, 1.32), color=GREEN, lw=1.6)
    arrow(ax, (2.82, 1.79), (2.82, 1.32), color=RED, lw=1.6)
    ax.text(0.96, 1.56, "все 4\nпериф.", ha="right", va="center", fontsize=7.6, color=GREEN, fontweight="bold")
    ax.text(2.94, 1.56, "хотя бы 1\nцентр.", ha="left", va="center", fontsize=7.6, color=RED, fontweight="bold")

    box(ax, 0.25, 0.38, 1.65, 0.90,
        "Вестибулярный\nнейронит",
        "Походка сохр.\nСтероиды, до 3 сут\nсимптоматич.",
        fc=GREEN_BG, ec=GREEN, title_color=GREEN, tfs=8.2, bfs=7.3, title_y=0.72, body_y=0.26)
    box(ax, 2.02, 0.38, 1.65, 0.90,
        "СТОП: риск\nинсульта ЗЦ",
        "Эвакуация / ОНМК,\nнаблюдение и МРТ",
        fc=RED_BG, ec=RED, title_color=RED, tfs=8.2, bfs=7.3, title_y=0.72, body_y=0.26)

    # Развилка под эпизодическим (Дикс-Холлпайк +/-)
    arrow(ax, (7.55, 3.05), (7.55, 1.32), color=GREEN, lw=1.6)
    arrow(ax, (10.35, 3.05), (10.35, 1.32), color=AMBER, lw=1.6)
    ax.text(7.42, 2.20, "типичный\nположительный\n(вверх + торсия)", ha="right", va="center",
            fontsize=8.0, color=GREEN, fontweight="bold")
    ax.text(10.48, 2.20, "отрицательный\nили атипичный", ha="left", va="center",
            fontsize=8.0, color=AMBER, fontweight="bold")

    box(ax, 6.20, 0.38, 2.68, 0.90,
        "ДППГ (задний канал)",
        "Маневр Эпли на месте;\nвизуализация не показана",
        fc=GREEN_BG, ec=GREEN, title_color=GREEN, tfs=8.8, bfs=7.8, title_y=0.70, body_y=0.28)
    box(ax, 9.05, 0.38, 2.70, 0.90,
        "ПАУЗА: пересмотр",
        "Roll-тест (гориз. канал), ортостаз,\nТИА ЗЦ, мигрень, болезнь Меньера",
        fc=AMBER_BG, ec=AMBER, title_color=AMBER, tfs=8.8, bfs=7.6, title_y=0.70, body_y=0.28)

    # Примечание внизу
    ax.text(6.0, 0.06,
            "Правило взаимоисключения (EM Cases 224): пробу Дикса — Холлпайка и комплекс HINTS+ одному пациенту одновременно не проводят.",
            ha="center", va="bottom", fontsize=8.3, color=MUT, style="italic")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    fig.savefig(imya, dpi=220)
    plt.close(fig)


def shema_hints_plus(imya="hints_plus.png"):
    """Схема HINTS+: три «исключателя» и один «подтвердитель»."""
    fig, ax = plt.subplots(figsize=(11.6, 6.4))
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(6.0, 6.62, "HINTS+: три компонента исключения центрального очага и один компонент подтверждения периферии",
            ha="center", va="top", fontsize=11.0, fontweight="bold", color=INK)

    # Условие применимости
    box(ax, 0.25, 5.74, 11.50, 0.60,
        "ОБЯЗАТЕЛЬНОЕ УСЛОВИЕ: острое постоянное головокружение + нистагм в покое (спонтанный или при взгляде на 30°)",
        fc=AMBER_BG, ec=AMBER, title_color=AMBER, tfs=9.2)

    # Заголовки столбцов
    cols = [(0.25, 2.75, "Компонент и роль"),
            (3.10, 4.25, "Периферический паттерн\n(необходимы ВСЕ 4 для нейронита)"),
            (7.45, 4.30, "Центральный паттерн\n(достаточно ОДНОГО для риска инсульта)")]
    for x, w, t in cols:
        ax.add_patch(FancyBboxPatch((x, 5.02), w, 0.58, boxstyle="round,pad=0.01,rounding_size=0.05",
                                    fc=NAVY, ec=NAVY, lw=1.0))
        ax.text(x + w / 2, 5.31, t, ha="center", va="center", fontsize=8.9,
                fontweight="bold", color="#ffffff", linespacing=1.22)

    rows = [
        ("1. Нистагм (N)\nИсключатель",
         "Однонаправленный горизонтальный\n(допустим лёгкий торсионный компонент);\nусиливается при взгляде в сторону быстрой фазы\n(закон Александера), подавляется фиксацией",
         "Меняющий направление при взгляде влево/вправо\n(двунаправленный), чисто вертикальный\nили чисто торсионный в покое\n(оценивать при отведении не более 30°)",
         BLUE_BG, BLUE),
        ("2. Тест косой\nдевиации (TS)\nИсключатель",
         "Отсутствие вертикального смещения глаза\nпри поочерёдном прикрытии глаз\n(лёгкий горизонтальный сдвиг не является\nцентральным признаком)",
         "Вертикальное или диагональное установочное\nдвижение открываемого глаза (положительный\ntest of skew — поражение отолито-глазо-\nдвигательных путей ствола или мозжечка)",
         BLUE_BG, BLUE),
        ("3. Слух (+)\nИсключатель",
         "Новой односторонней тугоухости нет\n(проба трения пальцев на расстоянии 2 см от уха\nвоспринимается симметрично с обеих сторон)",
         "Новая односторонняя потеря слуха\n(инфаркт в бассейне ПНМА / AICA поражает\nлабиринт и улитку; даже при периферическом\nлабиринтите требуется дообследование и ЛОР)",
         BLUE_BG, BLUE),
        ("4. Импульсный тест\nголовы (HI)\nПодтвердитель",
         "ЕСТЬ корригирующая саккада при быстром\nповороте головы на 10–15° в больную сторону\n(выпадение вестибулоокулярного рефлекса —\nподтверждает периферический нейронит)",
         "НЕТ корригирующей саккады (взгляд остаётся\nна цели при повороте в обе стороны) —\nпри наличии нистагма сохранённый ВОР\nуказывает на центральную дугу (инсульт ЗЦ)",
         GREEN_BG, GREEN),
    ]

    y = 3.88
    h = 1.02
    gap = 0.11
    for name, periph, centr, nbg, nec in rows:
        ax.add_patch(FancyBboxPatch((0.25, y), 2.75, h, boxstyle="round,pad=0.01,rounding_size=0.05",
                                    fc=nbg, ec=nec, lw=1.2))
        ax.text(1.625, y + h / 2, name, ha="center", va="center", fontsize=8.8,
                fontweight="bold", color=INK, linespacing=1.25)

        ax.add_patch(FancyBboxPatch((3.10, y), 4.25, h, boxstyle="round,pad=0.01,rounding_size=0.05",
                                    fc=GREEN_BG, ec=GREEN, lw=1.0))
        ax.text(3.24, y + h / 2, periph, ha="left", va="center", fontsize=8.0,
                color=INK, linespacing=1.28)

        ax.add_patch(FancyBboxPatch((7.45, y), 4.30, h, boxstyle="round,pad=0.01,rounding_size=0.05",
                                    fc=RED_BG, ec=RED, lw=1.0))
        ax.text(7.59, y + h / 2, centr, ha="left", va="center", fontsize=8.0,
                color=INK, linespacing=1.28)
        y -= (h + gap)

    ax.text(6.0, 0.10,
            "Формулировка в документации (EM Cases 225): вместо «нормальный / патологический HIT» указывать «корригирующая саккада присутствует / отсутствует».",
            ha="center", va="bottom", fontsize=8.1, color=MUT, style="italic")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    fig.savefig(imya, dpi=220)
    plt.close(fig)


def draw_eye(ax, cx, cy, iris_dx=0.0, iris_dy=0.0, r_x=0.30, r_y=0.18, iris_r=0.095):
    ax.add_patch(Ellipse((cx, cy), r_x * 2, r_y * 2, fc="#ffffff", ec=INK, lw=1.3, zorder=2))
    ax.add_patch(Circle((cx + iris_dx, cy + iris_dy), iris_r, fc="#5d8aa8", ec=INK, lw=0.9, zorder=3))
    ax.add_patch(Circle((cx + iris_dx, cy + iris_dy), iris_r * 0.45, fc=INK, ec=INK, lw=0.5, zorder=4))


def shema_glaza(imya="nistagm_i_vor.png"):
    """Наглядная схема: закон Александера, центральный нистагм, косая девиация и ВОР (HIT)."""
    fig, axes = plt.subplots(2, 2, figsize=(11.6, 6.4))
    for ax in axes.flat:
        ax.set_xlim(0, 5.6)
        ax.set_ylim(0, 3.0)
        ax.axis("off")

    # Панель А: Периферический нистагм (закон Александера)
    a = axes[0, 0]
    a.add_patch(FancyBboxPatch((0.06, 0.06), 5.48, 2.88, boxstyle="round,pad=0.02,rounding_size=0.12",
                               fc=GREEN_BG, ec=GREEN, lw=1.2))
    a.text(2.8, 2.78, "А. Периферический нистагм (закон Александера)", ha="center", va="top",
           fontsize=9.8, fontweight="bold", color=GREEN)
    a.text(2.8, 2.48, "Левосторонний нейронит: быстрая фаза всегда ВПРАВО (от больного уха)",
           ha="center", va="top", fontsize=7.9, color=MUT)
    gaze_specs = [
        (1.02, "Взгляд вправо 30°\n(усиливается)", -0.10, 3),
        (2.80, "Взгляд прямо\n(умеренный)", 0.0, 2),
        (4.58, "Взгляд влево 30°\n(ослабевает)", 0.10, 1),
    ]
    for gx, lbl, idx, n_arr in gaze_specs:
        draw_eye(a, gx - 0.34, 1.82, iris_dx=idx, r_x=0.28, r_y=0.16, iris_r=0.085)
        draw_eye(a, gx + 0.34, 1.82, iris_dx=idx, r_x=0.28, r_y=0.16, iris_r=0.085)
        for k in range(n_arr):
            yy = 1.40 - k * 0.14
            arrow(a, (gx + 0.38, yy), (gx - 0.38, yy), color=GREEN, lw=1.4 + 0.2 * n_arr)
        a.text(gx, 0.88, lbl, ha="center", va="top", fontsize=7.8, color=INK, linespacing=1.22)
    a.text(2.8, 0.18, "Направление быстрой фазы не меняется при смене направления взгляда",
           ha="center", va="bottom", fontsize=7.6, color=MUT, style="italic")

    # Панель Б: Центральный нистагм
    b = axes[0, 1]
    b.add_patch(FancyBboxPatch((0.06, 0.06), 5.48, 2.88, boxstyle="round,pad=0.02,rounding_size=0.12",
                               fc=RED_BG, ec=RED, lw=1.2))
    b.text(2.8, 2.78, "Б. Центральный нистагм (в покое, отведение 30°)", ha="center", va="top",
           fontsize=9.8, fontweight="bold", color=RED)
    b.text(2.8, 2.48, "Меняет направление со взглядом ИЛИ бьёт вертикально (вверх / вниз)",
           ha="center", va="top", fontsize=7.9, color=MUT)
    # Вправо
    draw_eye(b, 0.68, 1.82, iris_dx=-0.10, r_x=0.27, r_y=0.16, iris_r=0.085)
    draw_eye(b, 1.32, 1.82, iris_dx=-0.10, r_x=0.27, r_y=0.16, iris_r=0.085)
    arrow(b, (1.36, 1.34), (0.64, 1.34), color=RED, lw=1.9)
    b.text(1.00, 1.06, "Взгляд вправо →\nбьёт вправо", ha="center", va="top", fontsize=7.8, color=INK)
    # Влево
    draw_eye(b, 2.48, 1.82, iris_dx=0.10, r_x=0.27, r_y=0.16, iris_r=0.085)
    draw_eye(b, 3.12, 1.82, iris_dx=0.10, r_x=0.27, r_y=0.16, iris_r=0.085)
    arrow(b, (2.44, 1.34), (3.16, 1.34), color=RED, lw=1.9)
    b.text(2.80, 1.06, "Взгляд влево →\nбьёт влево", ha="center", va="top", fontsize=7.8, color=INK)
    # Вертикальный
    draw_eye(b, 4.28, 1.82, iris_dy=0.05, r_x=0.27, r_y=0.16, iris_r=0.085)
    draw_eye(b, 4.92, 1.82, iris_dy=0.05, r_x=0.27, r_y=0.16, iris_r=0.085)
    arrow(b, (4.60, 1.18), (4.60, 1.54), color=RED, lw=1.9)
    b.text(4.60, 1.06, "Вертикальный\n(вверх / вниз)", ha="center", va="top", fontsize=7.8, color=INK)
    b.text(2.8, 0.18, "При крайнем отведении (> 45°) возможен физиологический нистагм — не путать",
           ha="center", va="bottom", fontsize=7.5, color=MUT, style="italic")

    # Панель В: Тест косой девиации
    c = axes[1, 0]
    c.add_patch(FancyBboxPatch((0.06, 0.06), 5.48, 2.88, boxstyle="round,pad=0.02,rounding_size=0.12",
                               fc=BLUE_BG, ec=BLUE, lw=1.2))
    c.text(2.8, 2.78, "В. Тест косой девиации (Test of Skew)", ha="center", va="top",
           fontsize=9.8, fontweight="bold", color=NAVY)
    c.text(2.8, 2.48, "Поочерёдное прикрытие глаз при фиксации взгляда на переносице врача",
           ha="center", va="top", fontsize=7.9, color=MUT)
    # Шаг 1
    draw_eye(c, 0.85, 1.72, iris_dy=0.0, r_x=0.32, r_y=0.19, iris_r=0.10)
    c.add_patch(FancyBboxPatch((1.32, 1.46), 0.78, 0.52, boxstyle="round,pad=0.01,rounding_size=0.07",
                               fc="#d5dbdb", ec=MUT, lw=1.1, zorder=5))
    c.text(1.71, 1.72, "прикрыт", ha="center", va="center", fontsize=7.6, color=INK, zorder=6)
    c.text(1.28, 1.18, "1. Прикрытие\nодного глаза", ha="center", va="top", fontsize=7.9, color=INK)

    arrow(c, (2.28, 1.72), (2.82, 1.72), color=NAVY, lw=1.8)

    # Шаг 2
    c.add_patch(FancyBboxPatch((3.00, 1.46), 0.78, 0.52, boxstyle="round,pad=0.01,rounding_size=0.07",
                               fc="#d5dbdb", ec=MUT, lw=1.1, zorder=5))
    c.text(3.39, 1.72, "прикрыт", ha="center", va="center", fontsize=7.6, color=INK, zorder=6)
    draw_eye(c, 4.30, 1.72, iris_dy=0.06, r_x=0.32, r_y=0.19, iris_r=0.10)
    arrow(c, (4.82, 1.94), (4.82, 1.48), color=RED, lw=2.1)
    c.text(4.02, 1.18, "2. Открытый глаз смещается\nвертикально / по диагонали (+)",
           ha="center", va="top", fontsize=7.9, color=RED, fontweight="bold")
    c.text(2.8, 0.18, "Центральный признак — вертикальный / диагональный сдвиг; горизонтальный не учитывается",
           ha="center", va="bottom", fontsize=7.3, color=MUT, style="italic")

    # Панель Г: Импульсный тест головы
    d = axes[1, 1]
    d.add_patch(FancyBboxPatch((0.06, 0.06), 5.48, 2.88, boxstyle="round,pad=0.02,rounding_size=0.12",
                               fc=BOX, ec=NAVY, lw=1.2))
    d.text(2.8, 2.78, "Г. Импульсный тест головы (HIT, поворот 10–15°)", ha="center", va="top",
           fontsize=9.8, fontweight="bold", color=NAVY)
    d.text(2.8, 2.48, "Взгляд на носу врача; быстрый короткий импульс головы в сторону",
           ha="center", va="top", fontsize=7.9, color=MUT)
    # Саккада есть
    d.add_patch(FancyBboxPatch((0.22, 1.46), 5.16, 0.78, boxstyle="round,pad=0.01,rounding_size=0.07",
                               fc=GREEN_BG, ec=GREEN, lw=1.0))
    draw_eye(d, 0.72, 1.85, iris_dx=0.10, r_x=0.28, r_y=0.16, iris_r=0.085)
    arrow(d, (1.10, 1.85), (1.58, 1.85), color=GREEN, lw=1.8)
    draw_eye(d, 1.98, 1.85, iris_dx=0.0, r_x=0.28, r_y=0.16, iris_r=0.085)
    d.text(2.42, 1.85, "Саккада ЕСТЬ (периферия):\nглаза уходят с головой, затем\nрывком возвращаются к цели",
           ha="left", va="center", fontsize=8.0, color=INK, linespacing=1.24)
    # Саккады нет
    d.add_patch(FancyBboxPatch((0.22, 0.54), 5.16, 0.78, boxstyle="round,pad=0.01,rounding_size=0.07",
                               fc=RED_BG, ec=RED, lw=1.0))
    draw_eye(d, 0.72, 0.93, iris_dx=0.0, r_x=0.28, r_y=0.16, iris_r=0.085)
    arrow(d, (1.10, 0.93), (1.58, 0.93), color=RED, lw=1.8)
    draw_eye(d, 1.98, 0.93, iris_dx=0.0, r_x=0.28, r_y=0.16, iris_r=0.085)
    d.text(2.42, 0.93, "Саккады НЕТ (центральный риск):\nвзгляд не срывается (ВОР сохранён)\nпри наличии нистагма в покое",
           ha="left", va="center", fontsize=8.0, color=INK, linespacing=1.24)
    d.text(2.8, 0.18, "При сохранённом ВОР и нистагме в покое периферический нейронит не подтверждён",
           ha="center", va="bottom", fontsize=7.5, color=MUT, style="italic")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02, wspace=0.04, hspace=0.06)
    fig.savefig(imya, dpi=220)
    plt.close(fig)


def shema_chuvstvitelnost(imya="vizualizaciya_vs_hints.png"):
    """Ограничения ранней нейровизуализации при остром головокружении (Shah et al., 2023)."""
    fig, ax = plt.subplots(figsize=(11.6, 4.3))
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 4.4)
    ax.axis("off")

    ax.text(6.0, 4.24, "Ограничения ранней нейровизуализации при остром головокружении (EM Cases 225; Shah et al., 2023)",
            ha="center", va="top", fontsize=10.8, fontweight="bold", color=INK)

    # Блок 1: КТ / КТА
    box(ax, 0.25, 2.72, 3.65, 1.15,
        "КТ и КТА головы и шеи",
        "Низкая чувствительность к ишемии\nзадней циркуляции; НЕ исключает\nинфаркт ствола и мозжечка",
        fc=RED_BG, ec=RED, title_color=RED, tfs=9.3, bfs=8.1, title_y=0.77, body_y=0.32)
    box(ax, 4.10, 2.72, 7.65, 1.15,
        "Реальная задача КТ и КТА в приёмном отделении",
        "Исключить внутримозговое кровоизлияние и диссекцию позвоночной или базилярной\nартерии у пациентов с красными флагами или центральным результатом HINTS+.\nНормальная КТ не является основанием для исключения инсульта и выписки.",
        fc=BOX, ec=BORDER, title_color=NAVY, tfs=9.2, bfs=8.1, title_y=0.78, body_y=0.33)

    # Блок 2: Ранняя МРТ (0–48 ч)
    box(ax, 0.25, 1.38, 3.65, 1.15,
        "МРТ в первые 24–48 ч",
        "Чувствительность около 80 %\n(примерно каждый пятый инсульт\nЗЦ пропускается на ранней МРТ)",
        fc=AMBER_BG, ec=AMBER, title_color=AMBER, tfs=9.3, bfs=8.1, title_y=0.77, body_y=0.32)
    ax.add_patch(FancyBboxPatch((4.10, 1.38), 7.65, 1.15, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=BOX, ec=BORDER, lw=1.2, zorder=2))
    ax.text(4.32, 2.30, "Выявляемость ранней МРТ (24–48 ч) по данным метаанализа Shah et al. (2023):",
            ha="left", va="center", fontsize=8.8, fontweight="bold", color=NAVY, zorder=3)
    bx, by, bw, bh = 4.32, 1.76, 7.20, 0.34
    ax.add_patch(FancyBboxPatch((bx, by), bw * 0.80, bh, boxstyle="round,pad=0.0,rounding_size=0.04",
                                fc=BLUE, ec=BLUE, lw=0.8, zorder=3))
    ax.add_patch(FancyBboxPatch((bx + bw * 0.80, by), bw * 0.20, bh, boxstyle="round,pad=0.0,rounding_size=0.04",
                                fc=RED, ec=RED, lw=0.8, zorder=3))
    ax.text(bx + bw * 0.40, by + bh / 2, "~80 % выявлено", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color="#ffffff", zorder=4)
    ax.text(bx + bw * 0.90, by + bh / 2, "~20 % пропуск", ha="center", va="center",
            fontsize=8.2, fontweight="bold", color="#ffffff", zorder=4)
    ax.text(4.32, 1.52, "В первые 72 ч нейровизуализация в одиночку не исключает центральную причину (EM Cases 225).",
            ha="left", va="center", fontsize=8.0, color=MUT, zorder=3)

    # Блок 3: Многоуровневая клиническая защита
    box(ax, 0.25, 0.16, 11.50, 1.02,
        "Многоуровневая клиническая защита у постели пациента",
        "1) Скрининг красных флагов и 5 «D»  →  2) Оценка походки и равновесия  →  3) Временной профиль (постоянное / эпизодическое)\n→  4) Проба по показаниям (HINTS+ только при ОВС с нистагмом; Дикс — Холлпайк только при эпизодическом)  →  5) Наблюдение и МРТ при риске",
        fc=GREEN_BG, ec=GREEN, title_color=GREEN, tfs=9.3, bfs=8.0, title_y=0.76, body_y=0.31)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    fig.savefig(imya, dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    shema_marshrut()
    shema_hints_plus()
    shema_glaza()
    shema_chuvstvitelnost()
    print("Готово: marshrut_4shaga.png, hints_plus.png, nistagm_i_vor.png, vizualizaciya_vs_hints.png")

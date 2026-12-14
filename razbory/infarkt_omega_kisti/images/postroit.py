#!/usr/bin/env python3
"""Иллюстрации к клиническому разбору «Изолированный корковый парез кисти при инфаркте области омеги».

    python postroit.py

Строит четыре схемы для публикации (DejaVu Sans, палитра серии «Крещение поворотом»):
  1. ris1_omega_somatotopiya.png — аксиальная схема прецентральной извилины,
     «омеги кисти» (hand knob) и медиолатеральной соматотопии пальцев.
  2. ris2_chuvstvitelnost_loktevoy_vs_kora.png — сопоставление зоны снижения
     чувствительности при поражении локтевого нерва (строгое деление IV пальца)
     и при корковом очаге (размытая граница с вовлечением III–V пальцев).
  3. ris3_etiologiya_toast.png — распределение этиологических подтипов инфаркта
     области омеги по данным сводного обзора (n = 150).
  4. ris4_marshrut_wake_up.png — диагностическая и маршрутная развилка при
     остром изолированном парезе кисти, выявленном после пробуждения.
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, Ellipse

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.8,
    "axes.edgecolor": "#95a5a6",
    "axes.labelcolor": "#1c2833",
    "axes.titlesize": 10,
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
SVETLO_SERYY = "#f2f4f4"


def ris1_omega_somatotopiya() -> None:
    """Аксиальная схема прецентральной извилины, «омеги кисти» и её соматотопии."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 4.3), gridspec_kw={"width_ratios": [1.0, 1.25]})

    # --- Левая панель: схематичный аксиальный срез полушария ---
    ax1.set_xlim(-1.15, 1.15)
    ax1.set_ylim(-1.18, 1.18)
    ax1.set_aspect("equal")
    ax1.axis("off")

    theta = np.linspace(0, 2 * np.pi, 300)
    bx = 0.88 * np.cos(theta)
    by = 1.02 * np.sin(theta)
    ax1.fill(bx, by, color="#f8f9f9", edgecolor=TEMNYY, lw=1.4, zorder=1)
    ax1.plot([0, 0], [-1.02, 1.02], color=TEMNYY, lw=1.2, zorder=2)

    ax1.text(0, 1.07, "Кпереди (лобная доля)", ha="center", va="bottom", fontsize=8.0, color=SERYY)
    ax1.text(0, -1.07, "Кзади (теменная / затылочная)", ha="center", va="top", fontsize=8.0, color=SERYY)
    ax1.text(-0.93, 0, "R", ha="right", va="center", fontsize=8.5, fontweight="bold", color=SERYY)
    ax1.text(0.93, 0, "L", ha="left", va="center", fontsize=8.5, fontweight="bold", color=SERYY)

    # Левое полушарие (радиологически справа): борозды
    ax1.plot([0.24, 0.30], [0.78, 0.25], color=SINIY, lw=1.8, zorder=3)
    ax1.plot([0.08, 0.30, 0.68], [0.30, 0.25, 0.14], color=SINIY, lw=1.8, zorder=3)

    t_cs = np.linspace(0, 1, 150)
    cx = 0.04 + 0.78 * t_cs
    cy = -0.01 - 0.09 * t_cs - 0.17 * np.exp(-((t_cs - 0.44) / 0.11) ** 2)
    ax1.plot(cx, cy, color=KRASNYY, lw=2.3, zorder=4)

    # Заливка области омеги в прецентральной извилине
    t_hk = np.linspace(0.27, 0.61, 80)
    hk_x = 0.04 + 0.78 * t_hk
    hk_y_post = -0.01 - 0.09 * t_hk - 0.17 * np.exp(-((t_hk - 0.44) / 0.11) ** 2)
    hk_y_ant = hk_y_post + 0.17 * np.exp(-((t_hk - 0.44) / 0.16) ** 2) + 0.07
    ax1.fill(np.concatenate([hk_x, hk_x[::-1]]),
             np.concatenate([hk_y_post, hk_y_ant[::-1]]),
             color=SVETLO_KRASNYY, edgecolor=KRASNYY, lw=1.1, alpha=0.88, zorder=3)

    pc_x = 0.06 + 0.74 * t_cs
    pc_y = -0.24 - 0.08 * t_cs - 0.10 * np.exp(-((t_cs - 0.44) / 0.13) ** 2)
    ax1.plot(pc_x, pc_y, color=SERYY, lw=1.2, ls="--", zorder=3)

    # Контралатеральные борозды (серым фоном)
    ax1.plot(-cx, cy, color="#d0d3d4", lw=1.3, zorder=2)
    ax1.plot([-0.24, -0.30], [0.78, 0.25], color="#d0d3d4", lw=1.0, zorder=2)
    ax1.plot([-0.08, -0.30, -0.68], [0.30, 0.25, 0.14], color="#d0d3d4", lw=1.0, zorder=2)

    ax1.annotate("Верхняя лобная\nборозда", xy=(0.27, 0.56), xytext=(-0.82, 0.60),
                 fontsize=7.5, color=SINIY,
                 arrowprops=dict(arrowstyle="->", color=SINIY, lw=0.9, connectionstyle="arc3,rad=-0.12"))
    ax1.annotate("Прецентральная\nборозда", xy=(0.50, 0.19), xytext=(-0.82, 0.18),
                 fontsize=7.5, color=SINIY,
                 arrowprops=dict(arrowstyle="->", color=SINIY, lw=0.9, connectionstyle="arc3,rad=-0.08"))
    ax1.annotate("Область «омеги»\n(hand knob)", xy=(0.38, -0.10), xytext=(-0.82, -0.34),
                 fontsize=7.9, fontweight="bold", color=KRASNYY,
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.2, connectionstyle="arc3,rad=0.14"))
    ax1.annotate("Центральная\nборозда", xy=(0.68, -0.10), xytext=(-0.82, -0.76),
                 fontsize=7.5, color=TEMNYY,
                 arrowprops=dict(arrowstyle="->", color=TEMNYY, lw=0.9, connectionstyle="arc3,rad=0.18"))

    ax1.set_title("А. Ориентиры на аксиальном срезе", fontsize=9.5, pad=10)

    # --- Правая панель: увеличенная «омега» и соматотопия ---
    ax2.set_xlim(0.4, 9.6)
    ax2.set_ylim(0.1, 8.7)
    ax2.axis("off")

    x_om = np.linspace(0.8, 9.2, 240)
    # Глубокий и широкий изгиб центральной борозды кзади (форма перевёрнутой омеги)
    y_sulcus = 4.65 - 2.35 * np.exp(-((x_om - 5.0) / 1.95) ** 2)
    y_pre_top = np.full_like(x_om, 7.65)
    y_post_bot = y_sulcus - 1.15

    ax2.fill_between(x_om, y_sulcus, y_pre_top, color=SVETLO_SINIY, alpha=0.50, zorder=1)
    ax2.fill_between(x_om, y_post_bot, y_sulcus, color=SVETLO_ORANZH, alpha=0.45, zorder=1)
    ax2.plot(x_om, y_sulcus, color=TEMNYY, lw=2.1, zorder=3)
    ax2.plot(x_om, y_post_bot, color=SERYY, lw=1.0, ls="--", zorder=2)

    # Три зоны строго ВНУТРИ голубой прецентральной извилины, без пересечения границы борозды
    med_el = Ellipse((3.05, 5.15), width=2.55, height=1.60,
                     facecolor=SVETLO_KRASNYY, edgecolor=KRASNYY, lw=1.4, alpha=0.92, zorder=4)
    ax2.add_patch(med_el)
    ax2.text(3.05, 5.15, "Медиальный край\n(III–V или\nIV–V пальцы)", ha="center", va="center",
             fontsize=7.0, fontweight="bold", color="#7b241c", zorder=5)

    cen_el = Ellipse((5.0, 3.40), width=2.15, height=1.25,
                     facecolor="#d6eaf8", edgecolor=SINIY, lw=1.2, alpha=0.95, zorder=4)
    ax2.add_patch(cen_el)
    ax2.text(5.0, 3.40, "Центр\n(все пальцы)", ha="center", va="center",
             fontsize=7.0, fontweight="bold", color=SINIY, zorder=5)

    lat_el = Ellipse((6.95, 5.15), width=2.55, height=1.60,
                     facecolor=SVETLO_ZELENYY, edgecolor=ZELENYY, lw=1.4, alpha=0.92, zorder=4)
    ax2.add_patch(lat_el)
    ax2.text(6.95, 5.15, "Латеральный край\n(I–II пальцы)", ha="center", va="center",
             fontsize=7.0, fontweight="bold", color=ZELENYY, zorder=5)

    ax2.text(5.0, 7.25, "Прецентральная извилина (первичная моторная кора M1)",
             ha="center", va="center", fontsize=8.0, fontweight="bold", color=SINIY)
    ax2.text(0.8, 8.25, "← Медиальнее\n(к межполушарной щели)", ha="left", va="center", fontsize=7.3, color=SERYY)
    ax2.text(9.2, 8.25, "Латеральнее →\n(к сильвиевой щели)", ha="right", va="center", fontsize=7.3, color=SERYY)

    ax2.annotate("Локтевой\nпаттерн", xy=(2.45, 5.75), xytext=(1.55, 6.55),
                 fontsize=7.4, fontweight="bold", color=KRASNYY, ha="center",
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.0))
    ax2.annotate("Лучевой\nпаттерн", xy=(7.55, 5.75), xytext=(8.45, 6.55),
                 fontsize=7.4, fontweight="bold", color=ZELENYY, ha="center",
                 arrowprops=dict(arrowstyle="->", color=ZELENYY, lw=1.0))

    # Подпись S1 полностью ниже пунктирной границы, без наложений
    ax2.text(5.0, 0.52,
             "Постцентральная извилина (соматосенсорная кора S1)\n"
             "Смежное вовлечение даёт лёгкую гипестезию без строгой границы нерва",
             ha="center", va="center", fontsize=7.4, color=ORANZH,
             bbox=dict(boxstyle="round,pad=0.30", facecolor="#fef9e7", edgecolor="#f5cba7", lw=0.8))

    ax2.set_title("Б. Медиолатеральная соматотопия «омеги кисти»", fontsize=9.5, pad=10)

    fig.tight_layout(w_pad=1.0)
    fig.savefig(os.path.join(OUT_DIR, "ris1_omega_somatotopiya.png"))
    plt.close(fig)


def _draw_hand_base(ax, cx=0.0):
    """Рисует схематичный контур ладонной поверхности правой кисти (пальцы I..V слева направо)."""
    palm = FancyBboxPatch((cx - 1.55, 0.0), 3.1, 2.75, boxstyle="round,pad=0.12,rounding_size=0.45",
                          facecolor="#fdfefe", edgecolor=TEMNYY, lw=1.4, zorder=2)
    ax.add_patch(palm)
    wrist = FancyBboxPatch((cx - 1.0, -0.75), 2.0, 0.85, boxstyle="round,pad=0.05,rounding_size=0.15",
                           facecolor="#fdfefe", edgecolor=TEMNYY, lw=1.2, zorder=1)
    ax.add_patch(wrist)

    fingers = [
        (cx - 1.90, 1.35, 0.62, 1.75, 28, "I"),
        (cx - 1.15, 2.65, 0.56, 2.25, 3, "II"),
        (cx - 0.35, 2.75, 0.58, 2.55, 0, "III"),
        (cx + 0.45, 2.70, 0.56, 2.30, -2, "IV"),
        (cx + 1.22, 2.45, 0.52, 1.80, -6, "V"),
    ]
    for fx, fy, fw, fh, ang, lbl in fingers:
        fbox = FancyBboxPatch((fx - fw / 2, fy), fw, fh,
                              boxstyle="round,pad=0.04,rounding_size=0.25",
                              facecolor="#fdfefe", edgecolor=TEMNYY, lw=1.3, zorder=2)
        t = matplotlib.transforms.Affine2D().rotate_deg_around(fx, fy, ang) + ax.transData
        fbox.set_transform(t)
        ax.add_patch(fbox)
        rad = np.deg2rad(ang)
        tx = fx - np.sin(rad) * (fh + 0.38)
        ty = fy + np.cos(rad) * (fh + 0.38)
        ax.text(tx, ty, lbl, ha="center", va="center", fontsize=8.5, fontweight="bold", color=TEMNYY, zorder=6)


def ris2_chuvstvitelnost() -> None:
    """Сравнение зоны чувствительных расстройств: локтевой нерв vs корковый очаг."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 4.5))

    # --- Левая панель: периферический локтевой нерв ---
    ax1.set_xlim(-3.2, 3.2)
    ax1.set_ylim(-1.5, 6.9)
    ax1.set_aspect("equal")
    ax1.axis("off")

    _draw_hand_base(ax1, 0.0)

    ulnar_palm = Polygon([
        (0.45, 0.0), (1.55, 0.0), (1.65, 0.4), (1.65, 2.7), (0.45, 2.7)
    ], closed=True, facecolor=KRASNYY, alpha=0.35, edgecolor="none", zorder=3)
    ax1.add_patch(ulnar_palm)

    f5 = FancyBboxPatch((1.22 - 0.26, 2.45), 0.52, 1.80, boxstyle="round,pad=0.04,rounding_size=0.25",
                        facecolor=KRASNYY, alpha=0.40, edgecolor="none", zorder=3)
    t5 = matplotlib.transforms.Affine2D().rotate_deg_around(1.22, 2.45, -6) + ax1.transData
    f5.set_transform(t5)
    ax1.add_patch(f5)

    f4_half = FancyBboxPatch((0.45, 2.70), 0.28, 2.30, boxstyle="round,pad=0.02,rounding_size=0.12",
                             facecolor=KRASNYY, alpha=0.40, edgecolor="none", zorder=3)
    t4 = matplotlib.transforms.Affine2D().rotate_deg_around(0.45, 2.70, -2) + ax1.transData
    f4_half.set_transform(t4)
    ax1.add_patch(f4_half)

    ax1.plot([0.45, 0.53], [0.0, 5.15], color=KRASNYY, lw=1.8, ls="--", zorder=5)

    # Выноска в чистой зоне над пальцами / справа-сверху без пересечений
    ax1.annotate("Чёткая граница по средней\nлинии IV пальца (деление пополам)",
                 xy=(0.82, 4.78), xytext=(0.45, 6.38),
                 ha="center", va="center", fontsize=7.5, fontweight="bold", color=KRASNYY,
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#fdedec", edgecolor=KRASNYY, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=KRASNYY, lw=1.1, connectionstyle="arc3,rad=-0.18"))

    ax1.text(0.0, -1.20, "Гипестезия в пределах зоны n. ulnaris (типичная анатомия;\nпри поражении на уровне локтя — и тыл ульнарного края кисти)",
             ha="center", va="center", fontsize=7.4, color=TEMNYY)
    ax1.set_title("А. Поражение локтевого нерва", fontsize=9.5, pad=6)

    # --- Правая панель: корковый очаг (область омеги + S1) ---
    ax2.set_xlim(-3.2, 3.2)
    ax2.set_ylim(-1.5, 6.9)
    ax2.set_aspect("equal")
    ax2.axis("off")

    _draw_hand_base(ax2, 0.0)

    for fx, fy, fw, fh, ang, alp in [
        (1.22, 2.45, 0.52, 1.80, -6, 0.38),   # V
        (0.45, 2.70, 0.56, 2.30, -2, 0.28),   # IV весь
        (-0.35, 2.75, 0.58, 2.55, 0, 0.14),   # III частично
    ]:
        fb = FancyBboxPatch((fx - fw / 2, fy), fw, fh, boxstyle="round,pad=0.04,rounding_size=0.25",
                            facecolor=ORANZH, alpha=alp, edgecolor="none", zorder=3)
        tt = matplotlib.transforms.Affine2D().rotate_deg_around(fx, fy, ang) + ax2.transData
        fb.set_transform(tt)
        ax2.add_patch(fb)

    grad_patch = Ellipse((0.55, 2.35), width=2.2, height=1.35, facecolor=ORANZH, alpha=0.14, edgecolor="none", zorder=3)
    ax2.add_patch(grad_patch)

    ax2.annotate("Размытая граница: задействован\nвесь IV и частично III палец",
                 xy=(-0.08, 5.15), xytext=(0.55, 6.38),
                 ha="center", va="center", fontsize=7.5, fontweight="bold", color=ORANZH,
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#fef5e7", edgecolor=ORANZH, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=ORANZH, lw=1.1, connectionstyle="arc3,rad=0.10"))

    ax2.text(0.0, -1.20, "Неанатомический градиент (V > IV > III) или полная\nсохранность чувствительности; выход за зону одного нерва",
             ha="center", va="center", fontsize=7.4, color=TEMNYY)
    ax2.set_title("Б. Корковый очаг (омега кисти / S1)", fontsize=9.5, pad=6)

    fig.tight_layout(w_pad=0.8)
    fig.savefig(os.path.join(OUT_DIR, "ris2_chuvstvitelnost_loktevoy_vs_kora.png"))
    plt.close(fig)


def ris3_etiologiya_toast() -> None:
    """Этиологическая структура инфаркта области омеги по TOAST (сводный обзор, n = 150)."""
    kategorii = [
        "Атеросклероз крупных артерий\n(в т. ч. стеноз ВСА)",
        "Неуточнённая этиология\n(в т. ч. ESUS)",
        "Другая установленная\nэтиология (диссекция и др.)",
        "Кардиоэмболия\n(ФП, тромбы полостей)",
        "Болезнь мелких сосудов\n(лакунарный механизм)",
    ]
    n_pac = np.array([59, 38, 25, 20, 8])
    procenty = n_pac / 150.0 * 100.0
    cveta = [SINIY, SERYY, GOLUBOY, KRASNYY, ZELENYY]

    fig, ax = plt.subplots(figsize=(7.6, 3.3))
    y = np.arange(len(kategorii))[::-1]
    bars = ax.barh(y, procenty, height=0.60, color=cveta, edgecolor="none", zorder=3)

    for bar, n, p in zip(bars, n_pac, procenty):
        ax.text(bar.get_width() + 0.9, bar.get_y() + bar.get_height() / 2,
                f"{p:.1f} %  (n = {n})".replace(".", ","), va="center", ha="left", fontsize=8.3, color=TEMNYY, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(kategorii, fontsize=8.2)
    ax.set_xlim(0, 52)
    ax.set_xlabel("Доля пациентов в сводной выборке, % (n = 150)")
    ax.grid(axis="x", color="#dfe4e6", lw=0.6, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.text(51.2, 0.25,
            "Доли зависят от выборки:\nв серии Zhang et al. (2022)\nболезнь мелких сосудов\nи атеросклероз крупных\nартерий — по 35,3 %",
            ha="right", va="bottom", fontsize=7.6, color=TEMNYY,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8f9f9", edgecolor="#d5dbdb", lw=0.8))

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris3_etiologiya_toast.png"))
    plt.close(fig)


def ris4_marshrut_wake_up() -> None:
    """Схема принятия решения на догоспитальном и раннем стационарном этапах."""
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    ax.set_xlim(0, 10.6)
    ax.set_ylim(0, 6.5)
    ax.axis("off")

    def box(x, y, w, h, text, fc, ec, tc=TEMNYY, fs=7.4, bold=False):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10,rounding_size=0.16",
                           facecolor=fc, edgecolor=ec, lw=1.2, zorder=3)
        ax.add_patch(p)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=fs, color=tc, fontweight="bold" if bold else "normal",
                linespacing=1.34, zorder=4)

    def arrow(x1, y1, x2, y2, lbl="", lx=None, ly=None, col=TEMNYY):
        a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=11,
                            color=col, lw=1.2, zorder=2)
        ax.add_patch(a)
        if lbl:
            ax.text(lx if lx is not None else (x1 + x2) / 2,
                    ly if ly is not None else (y1 + y2) / 2,
                    lbl, ha="center", va="center", fontsize=7.1, color=col, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none"), zorder=5)

    # Уровень 1
    box(1.1, 5.45, 8.4, 0.85,
        "Остро возникший изолированный парез кисти (в т. ч. после пробуждения)\n"
        "Первичный осмотр: глюкометрия, ЭКГ (выявление ФП), шкала LAMS, оценка чувствительности",
        SVETLO_SINIY, SINIY, TEMNYY, fs=7.6, bold=True)

    # Уровень 2
    box(0.25, 3.62, 4.75, 1.30,
        "Признаки в пользу коркового очага:\n"
        "• сосудистые факторы риска (ФП, АГ, атеросклероз)\n"
        "• неанатомическая граница гипестезии / градиент\n"
        "• слабость мышц разных нервов; асимметрия кистей (Барре)\n"
        "• свисание кисти с синкинетическим разгибанием\n"
        "  при сжатии кулака",
        SVETLO_KRASNYY, KRASNYY, TEMNYY, fs=7.1)

    box(5.60, 3.70, 4.75, 1.15,
        "Сомнительная картина («похоже на периферический нерв»):\n"
        "• изолированная слабость после сна без боли в локте\n"
        "• низкий балл по LAMS (0–1) и частичный регресс в пути\n"
        "• без нейровизуализации корковый инфаркт\n"
        "  на догоспитальном этапе исключить невозможно",
        SVETLO_ORANZH, ORANZH, TEMNYY, fs=7.1)

    arrow(4.0, 5.45, 2.6, 4.90, col=KRASNYY)
    arrow(6.6, 5.45, 8.0, 4.90, col=ORANZH)

    # Уровень 3
    box(0.55, 1.98, 9.5, 1.22,
        "Единая догоспитальная тактика: ведение по строке ОНМК (приказ ДЗМ № 535)\n"
        "Эвакуация на носилках по Приложению 19: LAMS ≥ 4 и ≤ 4 ч — «Инсультная сеть»;\n"
        "LAMS < 4 или > 4 ч — ближайший стационар с отделением для больных с ОНМК\n"
        "Фиксация времени «последний раз видели здоровым» (до сна) и времени пробуждения",
        "#ebf5fb", SINIY, TEMNYY, fs=7.4, bold=True)

    arrow(2.6, 3.70, 4.0, 3.30, col=SINIY)
    arrow(8.0, 3.70, 6.6, 3.30, col=SINIY)

    # Уровень 4
    box(0.25, 0.25, 4.45, 1.32,
        "Нативная КТ головного мозга\n"
        "• Исключает внутричерепное кровоизлияние\n"
        "• Очаг в «омеге» (до 1–1,5 см) на КТ\n"
        "  в первые часы часто не визуализируется\n"
        "• Отрицательная КТ ≠ периферический нерв",
        SVETLO_SERYY, SERYY, TEMNYY, fs=7.1)

    box(5.90, 0.25, 4.45, 1.32,
        "МРТ головного мозга (DWI + FLAIR)\n"
        "• Метод выбора: выявляет очаг в «омеге»\n"
        "• При wake-up stroke несоответствие DWI+ / FLAIR−\n"
        "  открывает окно для ТЛТ при инвалидизирующем дефиците\n"
        "• Поиск источника эмболии (ВСА, ФП), профилактика",
        SVETLO_ZELENYY, ZELENYY, TEMNYY, fs=7.1)

    arrow(4.0, 1.98, 2.5, 1.62, col=TEMNYY)
    arrow(6.6, 1.98, 8.1, 1.62, col=ZELENYY)
    arrow(4.78, 0.91, 5.82, 0.91, lbl="КТ норм.", ly=1.18, col=ZELENYY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "ris4_marshrut_wake_up.png"))
    plt.close(fig)


if __name__ == "__main__":
    ris1_omega_somatotopiya()
    ris2_chuvstvitelnost()
    ris3_etiologiya_toast()
    ris4_marshrut_wake_up()
    print("Построены 4 иллюстрации в", OUT_DIR)

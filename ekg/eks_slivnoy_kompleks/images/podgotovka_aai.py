#!/usr/bin/env python3
"""Подготовка иллюстраций второго наблюдения (предсердная стимуляция, AAI).

    python podgotovka_aai.py <путь к исходной фотографии плёнки>

Исходник — фотография двенадцатиканальной плёнки (25 мм/с, 10 мм/мВ) в личном
архиве автора; в репозиторий не входит, поскольку содержит дату записи.
Обработка: поворот левой части листа на 0,5°, правой части (за перегибом
листа) на 3,7° и её масштабирование ×1,048 до шага сетки левой части; кадрирование
без служебной строки с датой и без измерительной колонки. Сигнал не изменяется.

Строит:
  ekg_aai_konechnosti.png — отведения I–III, aVR–aVF;
  ekg_aai_grudnye.png     — отведения V1–V6;
  ekg_aai_ritm.png        — ритмическая полоска II в две строки;
  eks_sravnenie.png       — навязанный желудочковый комплекс первой плёнки
                            и навязанный предсердный комплекс второй плёнки
                            в одном масштабе (8,8 пикселя на 1 мм).
"""

from __future__ import annotations

import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageEnhance

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PX_MM = 8.8          # шаг сетки второй плёнки: 44 пикселя на 5 мм
PX_MM_PERVAYA = 7.0  # шаг сетки первой плёнки: 35 пикселей на 5 мм

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.6,
                     "savefig.dpi": 220, "savefig.bbox": "tight", "savefig.facecolor": "white"})


def hcat(a: Image.Image, b: Image.Image) -> Image.Image:
    im = Image.new("RGB", (a.width + b.width, max(a.height, b.height)), (255, 255, 255))
    im.paste(a, (0, 0))
    im.paste(b, (a.width, 0))
    return im


def vcat(a: Image.Image, b: Image.Image, zazor: int = 12) -> Image.Image:
    im = Image.new("RGB", (max(a.width, b.width), a.height + b.height + zazor), (255, 255, 255))
    im.paste(a, (0, 0))
    im.paste(b, (0, a.height + zazor))
    return im


def main(ishodnik: str) -> None:
    src = Image.open(ishodnik).convert("RGB")
    lev = src.crop((250, 40, 3215, 960)).rotate(0.5, resample=Image.BICUBIC, fillcolor=(255, 255, 255))
    prav = src.crop((3215, 60, 3960, 976)).rotate(3.7, resample=Image.BICUBIC, fillcolor=(255, 255, 255))
    prav = prav.resize((int(prav.width * 1.048), int(prav.height * 1.048)), Image.LANCZOS)

    lev.crop((0, 100, 1960, 610)).save(os.path.join(OUT_DIR, "ekg_aai_konechnosti.png"))
    hcat(lev.crop((1970, 100, 2960, 650)), prav.crop((24, 164, 740, 714))).save(
        os.path.join(OUT_DIR, "ekg_aai_grudnye.png"))
    ritm = hcat(lev.crop((0, 600, 2960, 830)), prav.crop((24, 680, 740, 910)))
    pol = ritm.width // 2
    vcat(ritm.crop((0, 0, pol, ritm.height)), ritm.crop((pol, 0, ritm.width, ritm.height))).save(
        os.path.join(OUT_DIR, "ekg_aai_ritm.png"))

    pervaya = Image.open(os.path.join(OUT_DIR, "ekg_eks.png")).convert("RGB")
    k = PX_MM / PX_MM_PERVAYA
    fr1 = pervaya.crop((180, 40, 420, 200))
    fr1 = fr1.resize((int(fr1.width * k), int(fr1.height * k)), Image.LANCZOS)
    fr2 = ImageEnhance.Brightness(lev.crop((250, 100, 550, 300))).enhance(1.3)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.0))
    for ax, fr in ((ax1, fr1), (ax2, fr2)):
        ax.imshow(fr)
        ax.set_xticks([])
        ax.set_yticks([])
    ax1.set_title("А. Желудочковая стимуляция (наблюдение 1)", fontsize=9.0, fontweight="bold")
    ax2.set_title("Б. Предсердная стимуляция, AAI (наблюдение 2)", fontsize=9.0, fontweight="bold")
    ax1.annotate("спайк", xy=(58, 150), xytext=(95, 175), fontsize=7.6, color="#a93226",
                 arrowprops=dict(arrowstyle="->", color="#a93226", lw=0.9))
    ax1.annotate("широкий QRS\nсразу за спайком", xy=(85, 40), xytext=(120, 30), fontsize=7.6, color="#a93226",
                 arrowprops=dict(arrowstyle="->", color="#a93226", lw=0.9))
    ax2.annotate("спайк", xy=(41, 30), xytext=(52, 14), fontsize=7.6, color="#a93226",
                 arrowprops=dict(arrowstyle="->", color="#a93226", lw=0.9))
    ax2.annotate("", xy=(39, 100), xytext=(87, 100), arrowprops=dict(arrowstyle="<->", color="#2471a3", lw=1.1))
    ax2.text(64, 118, "≈ 0,22 с", ha="center", fontsize=7.6, color="#2471a3")
    ax2.annotate("узкий QRS", xy=(98, 40), xytext=(130, 30), fontsize=7.6, color="#a93226",
                 arrowprops=dict(arrowstyle="->", color="#a93226", lw=0.9))
    fig.tight_layout(w_pad=1.0)
    fig.savefig(os.path.join(OUT_DIR, "eks_sravnenie.png"))
    plt.close(fig)
    print("Готово:", OUT_DIR)


if __name__ == "__main__":
    main(sys.argv[1])

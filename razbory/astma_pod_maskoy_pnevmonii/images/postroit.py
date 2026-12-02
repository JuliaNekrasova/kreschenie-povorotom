#!/usr/bin/env python3
"""Иллюстрации к разбору «Обострение бронхиальной астмы под маской пневмонии»."""

from __future__ import annotations
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

PAPKA = Path(__file__).resolve().parent

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.2,
    "axes.titleweight": "bold",
    "axes.edgecolor": "#95a5a6",
    "axes.labelcolor": "#1c2833",
    "axes.titlecolor": "#1c2833",
    "xtick.color": "#566573",
    "ytick.color": "#566573",
    "grid.color": "#dfe4e6",
    "grid.linewidth": 0.6,
    "axes.grid": True,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})


def postroit_fet_i_potok() -> None:
    """А — петля экспираторного потока-объёма в покое и при форсированном выдохе;
    Б — опорожнение ФЖЕЛ во времени и время форсированного выдоха (FET)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.35))
    fig.subplots_adjust(wspace=0.28)

    # --- Панель А: кривые поток-объём выдоха (% от ФЖЕЛ)
    v = np.linspace(0, 100, 400)  # % выдохнутой ФЖЕЛ (0 = ОЕЛ, 100 = ООЛ)
    # Нормальная максимальная огибающая выдоха
    norm_env = np.where(
        v < 15,
        8.2 * (v / 15.0) ** 0.7,
        8.2 * ((100.0 - v) / 85.0) ** 0.95,
    )
    # Огибающая при умеренной бронхиальной обструкции ("провисание" кривой)
    obstr_env = np.where(
        v < 14,
        4.6 * (v / 14.0) ** 0.75,
        4.6 * ((100.0 - v) / 86.0) ** 1.85,
    )
    # Спокойное дыхание (ЧДД ~20, ДО ~18% ФЖЕЛ, в верхней половине ёмкости)
    v_tidal = np.linspace(22, 46, 200)
    flow_tidal = 1.15 * np.sin(np.pi * (v_tidal - 22) / 24.0)

    ax1.plot(v, norm_env, color="#7f8c8d", linestyle="--", linewidth=1.3,
             label="норма (форсированный выдох)")
    ax1.plot(v, obstr_env, color="#1f618d", linewidth=2.1,
             label="умеренная обструкция (форсированный)")
    ax1.plot(v_tidal, flow_tidal, color="#27ae60", linewidth=2.0,
             label="спокойный выдох (ЧДД 21)")

    # Участок ограничения потока и генерации свистов
    mask_wheeze = v >= 32
    ax1.fill_between(v[mask_wheeze], 0, obstr_env[mask_wheeze],
                     color="#f5b7b1", alpha=0.45)
    ax1.annotate(
        "динамическое сжатие бронхов:\nограничение потока и свисты",
        xy=(58, obstr_env[232]), xytext=(33, 5.5),
        fontsize=8.0, color="#922b21",
        arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.9),
    )
    ax1.annotate(
        "ниже огибающей:\nсвистов нет",
        xy=(34, 1.15), xytext=(4, 2.55),
        fontsize=8.0, color="#1e8449",
        arrowprops=dict(arrowstyle="->", color="#1e8449", lw=0.9),
    )

    ax1.set_xlim(0, 100)
    ax1.set_ylim(0, 9.0)
    ax1.set_xlabel("Выдохнутая доля ФЖЕЛ, %")
    ax1.set_ylabel("Экспираторный поток, л/с")
    ax1.set_title("А. Ограничение потока при выдохе")
    ax1.legend(loc="upper right", fontsize=7.4, frameon=True, facecolor="white")

    # --- Панель Б: выдохнутый объём по времени и порог FET = 6 с
    t = np.linspace(0, 10, 400)
    # Норма: завершение к ~3,5 с
    vol_norm = np.minimum(100.0, 100.0 * (1.0 - np.exp(-t / 0.85)))
    vol_norm = np.where(t <= 3.6, vol_norm / vol_norm[int(3.6 / 10 * 399)] * 100.0, 100.0)
    # Обструкция: медленный хвост выдоха > 6 с
    vol_obstr = 100.0 * (1.0 - 0.62 * np.exp(-t / 0.9) - 0.38 * np.exp(-t / 4.2))
    vol_obstr = np.minimum(100.0, vol_obstr / vol_obstr[-1] * 100.0)

    ax2.plot(t, vol_norm, color="#7f8c8d", linestyle="--", linewidth=1.5,
             label="норма (FET 3–4 с)")
    ax2.plot(t, vol_obstr, color="#c0392b", linewidth=2.1,
             label="бронхиальная обструкция (FET > 6 с)")
    ax2.axvline(6.0, color="#2c3e50", linestyle=":", linewidth=1.2)
    ax2.text(6.18, 22, "порог FET = 6 с\n(аускультация\nнад трахеей)",
             fontsize=8.0, color="#2c3e50")

    ax2.annotate("завершение\nпотока ~3,6 с", xy=(3.6, 99), xytext=(0.7, 78),
                 fontsize=8.0, color="#566573",
                 arrowprops=dict(arrowstyle="->", color="#566573", lw=0.9))
    ax2.annotate("длительный низкопоточный\nхвост выдоха", xy=(7.5, 92), xytext=(4.8, 56),
                 fontsize=8.0, color="#922b21",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.9))

    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 106)
    ax2.set_xlabel("Время форсированного выдоха, с")
    ax2.set_ylabel("Выдохнутая доля ФЖЕЛ, %")
    ax2.set_title("Б. Время форсированного выдоха (FET)")
    ax2.legend(loc="lower right", fontsize=7.5, frameon=True, facecolor="white")

    fig.savefig(PAPKA / "fet_i_potok.png")
    plt.close(fig)


def postroit_vq_i_shunt() -> None:
    """Зависимость PaO₂ и SpO₂ от фракции вдыхаемого кислорода (FiO₂)
    при низком отношении вентиляция/перфузия (V/Q mismatch) и при истинном шунте."""
    fig, ax = plt.subplots(figsize=(6.8, 3.2))

    fio2 = np.linspace(0.21, 0.60, 200)

    def pao2_to_spo2(p: np.ndarray) -> np.ndarray:
        # Уравнение Северхауса — Хилла (pH 7,40)
        return 100.0 / (1.0 + 23400.0 / (p ** 3 + 150.0 * p))

    # Идеальная альвеола за вычетом умеренного V/Q несоответствия:
    # при FiO2=0,21 альвеолярная гетерогенность даёт PaO2 ~60 мм рт. ст. (SpO2 ~91 %),
    # но при повышении FiO2 до 0,30–0,35 плохо вентилируемые альвеолы промываются O2
    pao2_vq = 60.0 + (fio2 - 0.21) * 420.0 * (1.0 - 0.35 * np.exp(-(fio2 - 0.21) / 0.06))
    spo2_vq = pao2_to_spo2(pao2_vq)

    # Истинный внутрилёгочный шунт 30 % (массивная консолидация / ателектаз):
    # шунтируемая венозная кровь не контактирует с альвеолярным газом
    pao2_shunt30 = 54.0 + (fio2 - 0.21) * 38.0
    spo2_shunt30 = pao2_to_spo2(pao2_shunt30)

    # Умеренный шунт 20 %
    pao2_shunt20 = 58.0 + (fio2 - 0.21) * 95.0
    spo2_shunt20 = pao2_to_spo2(pao2_shunt20)

    ax.plot(fio2 * 100, spo2_vq, color="#1f618d", linewidth=2.2,
            label="низкое V/Q (умеренное обострение БА или ограниченная пневмония)")
    ax.plot(fio2 * 100, spo2_shunt20, color="#d68910", linewidth=1.8, linestyle="-.",
            label="внутрилёгочный шунт ~20 %")
    ax.plot(fio2 * 100, spo2_shunt30, color="#c0392b", linewidth=2.0, linestyle="--",
            label="истинный шунт ~30 % (массивная долевая консолидация / ОРДС)")

    ax.scatter([21, 32], [91.0, pao2_to_spo2(np.array([pao2_vq[56]]))[0]],
               color="#1f618d", zorder=5, s=28)
    ax.annotate("атмосферный воздух:\nSpO₂ ~91 %", xy=(21, 91.0), xytext=(21.5, 97.4),
                fontsize=8.1, color="#1f618d",
                arrowprops=dict(arrowstyle="->", color="#1f618d", lw=0.9))
    ax.annotate("ингаляция O₂: быстрый\nрост SpO₂ ≥ 95 %", xy=(32, 97.9), xytext=(41.5, 97.6),
                fontsize=8.1, color="#1f618d",
                arrowprops=dict(arrowstyle="->", color="#1f618d", lw=0.9))

    ax.axhline(94, color="#95a5a6", linestyle=":", linewidth=0.9)
    ax.set_xlim(20, 60)
    ax.set_ylim(85, 100.5)
    ax.set_xlabel("Фракция кислорода во вдыхаемой смеси (FiO₂), %")
    ax.set_ylabel("Насыщение гемоглобина (SpO₂), %")
    ax.set_title("Ответ SpO₂ на кислородотерапию при низком V/Q и при шунте", pad=10)
    ax.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="white")

    fig.savefig(PAPKA / "vq_shunt_o2.png")
    plt.close(fig)


if __name__ == "__main__":
    postroit_fet_i_potok()
    postroit_vq_i_shunt()
    print("OK")

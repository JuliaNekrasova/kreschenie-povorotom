#!/usr/bin/env python3
"""Сборка карманных карточек чек-листов (A5, две стороны).

    python _tools/sobrat_kartochki.py                 # все карточки
    python _tools/sobrat_kartochki.py bol_v_grudi     # указанные папки
    python _tools/sobrat_kartochki.py --vse-v-odin    # плюс общий файл для печати

Источник — cheklisty/<папка>/kartochka.md, стиль — cheklisty/_kartochka_a5.css.
Результат — cheklisty/<папка>/kartochka_a5.pdf; общий файл —
cheklisty/kartochki_a5.pdf (карточки подряд, по две страницы на каждую).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
CHEKLISTY = KOREN / "cheklisty"
STIL = CHEKLISTY / "_kartochka_a5.css"


def v_html(istochnik: Path) -> str:
    return subprocess.run(
        ["pandoc", istochnik.name, "-t", "html5"],
        cwd=istochnik.parent, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout


def sobrat_html(fragmenty: list[str], cel: Path) -> None:
    vremennyy = cel.parent / "_kartochka.html"
    vremennyy.write_text(
        '<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Карточка</title></head><body>\n'
        + "\n".join(fragmenty) + "\n</body></html>",
        encoding="utf-8",
    )
    try:
        subprocess.run(
            ["weasyprint", "-s", str(STIL), vremennyy.name, cel.name],
            cwd=cel.parent, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
    finally:
        vremennyy.unlink(missing_ok=True)


def stranits(pdf: Path) -> int:
    import pypdf
    return len(pypdf.PdfReader(str(pdf)).pages)


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    argumenty = [a for a in sys.argv[1:] if not a.startswith("--")]
    vse_v_odin = "--vse-v-odin" in sys.argv
    papki = sorted(p for p in CHEKLISTY.iterdir() if (p / "kartochka.md").exists())
    if argumenty:
        papki = [p for p in papki if p.name in argumenty]
    fragmenty = []
    for papka in papki:
        html = v_html(papka / "kartochka.md")
        cel = papka / "kartochka_a5.pdf"
        sobrat_html([html], cel)
        n = stranits(cel)
        pometka = "" if n == 2 else "  ← не две страницы!"
        print(f"{cel.relative_to(KOREN)} — {n} стр.{pometka}")
        fragmenty.append(html)
    if vse_v_odin and fragmenty:
        cel = CHEKLISTY / "kartochki_a5.pdf"
        sobrat_html(fragmenty, cel)
        print(f"{cel.relative_to(KOREN)} — {stranits(cel)} стр.")


if __name__ == "__main__":
    main()

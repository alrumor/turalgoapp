"""Precalcula el dataset en un pickle para acelerar el arranque en Render.

Uso (desde la carpeta del proyecto):

    python precompute.py

Lee `Dataset_TFG.xlsx` (hoja H1234) una sola vez y guarda `Dataset_TFG.pkl`.
El servidor Shiny carga ese pickle al arrancar, de modo que no necesita
importar openpyxl ni parsear el Excel en cada despertar.
Hay que volver a ejecutarlo si cambia el Excel.
"""

from __future__ import annotations

import time
from pathlib import Path

import pandas as pd

APP_DIR = Path(__file__).resolve().parent
SOURCE_PATH = APP_DIR / "Dataset_TFG.xlsx"
TARGET_PATH = APP_DIR / "Dataset_TFG.pkl"
SHEET_NAME = "H1234"


def build() -> None:
    started = time.time()
    if not SOURCE_PATH.exists():
        raise FileNotFoundError(f"No se encuentra el Excel: {SOURCE_PATH}")
    df = pd.read_excel(SOURCE_PATH, sheet_name=SHEET_NAME, engine="openpyxl")
    df.to_pickle(TARGET_PATH)
    size_kb = TARGET_PATH.stat().st_size / 1024
    print(
        f"Dataset_TFG.pkl generado: {df.shape[0]} filas x {df.shape[1]} columnas, "
        f"{size_kb:.1f} KB ({time.time() - started:.1f}s)"
    )


if __name__ == "__main__":
    build()

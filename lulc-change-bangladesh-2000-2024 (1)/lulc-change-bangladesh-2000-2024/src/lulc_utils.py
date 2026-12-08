"""Shared paths, class order, colours and data loaders for the LULC project."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"

# Fixed class order used everywhere (tables, charts, colours).
CLASSES = ["Vegetation", "Agriculture", "Built-up", "Waterbody", "Bareland"]
YEARS = [2000, 2006, 2012, 2018, 2024]
N_YEARS = YEARS[-1] - YEARS[0]  # 24

# Chart colours stay close to the map legend (blue water, dark/light green,
# red built-up, tan bareland) but are deepened so they pass a colour-vision
# and contrast check on a white background.
COLORS = {
    "Vegetation": "#1f7a2a",
    "Agriculture": "#78ad10",
    "Built-up": "#d62828",
    "Waterbody": "#2a5bd7",
    "Bareland": "#b0702a",
}
INK = "#1f2937"       # text
MUTED = "#6b7280"     # secondary text
GRID = "#e5e7eb"      # recessive grid lines


def load_area() -> pd.DataFrame:
    """Class area in km2: rows = classes, columns = years (int)."""
    df = pd.read_csv(DATA / "area_km2.csv", index_col="class")
    df.columns = df.columns.astype(int)
    return df.loc[CLASSES, YEARS]


def load_transition() -> pd.DataFrame:
    """Transition matrix in km2: rows = class in 2000, columns = class in 2024."""
    df = pd.read_csv(DATA / "transition_matrix_km2.csv", index_col="from_2000")
    return df.loc[CLASSES, CLASSES]


def load_confusion() -> pd.DataFrame:
    """Confusion matrix of counts: rows = reference class, columns = classified."""
    return pd.read_csv(DATA / "confusion_matrix.csv", index_col="reference")

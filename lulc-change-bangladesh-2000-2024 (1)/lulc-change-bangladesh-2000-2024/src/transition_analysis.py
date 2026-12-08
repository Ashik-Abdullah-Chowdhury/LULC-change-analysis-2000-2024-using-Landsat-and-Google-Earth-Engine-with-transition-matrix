"""Class persistence, gross loss/gain and the largest conversions (2000 -> 2024).

Reads  data/transition_matrix_km2.csv
Writes results/transition_summary.csv
       results/top_conversions.csv
"""
import pandas as pd

from lulc_utils import CLASSES, DATA, RESULTS, load_transition


def main() -> None:
    RESULTS.mkdir(exist_ok=True)
    c = load_transition()               # C[i, j]: area in class i (2000) now in class j (2024)
    row_total = c.sum(axis=1)           # R_i  : class area in 2000
    col_total = c.sum(axis=0)           # R'_j : class area in 2024
    diag = pd.Series({k: c.loc[k, k] for k in CLASSES})

    summary = pd.DataFrame(
        {
            "area_2000_km2": row_total,
            "area_2024_km2": col_total,
            "persisted_km2": diag,
            "persistence_pct": diag / row_total * 100,
            "gross_loss_km2": row_total - diag,
            "gross_gain_km2": col_total - diag,
        }
    )
    summary["net_change_km2"] = summary["gross_gain_km2"] - summary["gross_loss_km2"]
    summary = summary.round(2)
    summary.index.name = "class"
    summary.to_csv(RESULTS / "transition_summary.csv")

    # Off-diagonal cells ranked by size, with the share of the source class they represent.
    rows = []
    for src in CLASSES:
        for dst in CLASSES:
            if src != dst:
                rows.append(
                    {
                        "from_2000": src,
                        "to_2024": dst,
                        "area_km2": c.loc[src, dst],
                        "pct_of_source_class": c.loc[src, dst] / row_total[src] * 100,
                    }
                )
    top = pd.DataFrame(rows).sort_values("area_km2", ascending=False).round(2)
    top.to_csv(RESULTS / "top_conversions.csv", index=False)

    print(summary.to_string(), "\n")
    print("Largest conversions")
    print(top.head(8).to_string(index=False))

    # Consistency check: net change must equal the 2024 minus 2000 class area.
    published = pd.read_csv(DATA / "net_change_published.csv", index_col="class").loc[CLASSES]
    gap = (summary["net_change_km2"] - published["net_change_km2"]).abs().max()
    print(f"\nLargest gap between transition-based and published net change: {gap:.2f} km2")


if __name__ == "__main__":
    main()

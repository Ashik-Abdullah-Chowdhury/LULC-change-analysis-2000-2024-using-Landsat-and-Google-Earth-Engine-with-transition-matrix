"""Area, share, net change and annual rate of change for each LULC class.

Reads  data/area_km2.csv
Writes results/change_summary.csv   (2000 -> 2024 summary)
       results/interval_change.csv  (km2 change between consecutive dates)

It also compares the computed summary with the published table
(data/net_change_published.csv) as a consistency check.
"""
import pandas as pd

from lulc_utils import CLASSES, DATA, N_YEARS, RESULTS, YEARS, load_area


def main() -> None:
    RESULTS.mkdir(exist_ok=True)
    area = load_area()
    share = area / area.sum() * 100

    first, last = YEARS[0], YEARS[-1]
    summary = pd.DataFrame(
        {
            "area_2000_km2": area[first],
            "area_2024_km2": area[last],
            "net_change_km2": area[last] - area[first],
            "net_change_pct": (area[last] - area[first]) / area[first] * 100,
            "share_change_pp": share[last] - share[first],
            "annual_rate_km2_yr": (area[last] - area[first]) / N_YEARS,
        }
    ).round(2)
    summary.index.name = "class"
    summary.to_csv(RESULTS / "change_summary.csv")

    # Change between consecutive reference dates (km2 and km2 per year).
    intervals = {}
    for a, b in zip(YEARS[:-1], YEARS[1:]):
        intervals[f"{a}-{b}"] = area[b] - area[a]
    interval_df = pd.DataFrame(intervals).round(2)
    interval_df.index.name = "class"
    interval_df.to_csv(RESULTS / "interval_change.csv")

    print("Net change 2000 -> 2024")
    print(summary.to_string(), "\n")
    print("Change between consecutive dates (km2)")
    print(interval_df.to_string(), "\n")

    # Consistency check against the published table.
    published = pd.read_csv(DATA / "net_change_published.csv", index_col="class").loc[CLASSES]
    diff = (summary - published).abs().max()
    print("Largest absolute difference from the published table (per column):")
    print(diff.round(3).to_string())


if __name__ == "__main__":
    main()

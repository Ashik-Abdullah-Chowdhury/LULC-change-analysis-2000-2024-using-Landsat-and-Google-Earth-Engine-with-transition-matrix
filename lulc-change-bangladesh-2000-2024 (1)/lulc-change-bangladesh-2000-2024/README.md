# 🛰️ Land Cover Change in Western Bangladesh, 2000–2024

**24 years of land use / land cover change along the Ganges–Padma floodplain, mapped from Landsat imagery with Google Earth Engine and a Random Forest classifier.**

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![Data: Landsat 5/7/8](https://img.shields.io/badge/data-Landsat%205%20%7C%207%20%7C%208-orange)
![Platform: Google Earth Engine](https://img.shields.io/badge/platform-Google%20Earth%20Engine-4285F4)

| 2000 | 2024 |
|:--:|:--:|
| ![LULC 2000](maps/lulc_2000.png) | ![LULC 2024](maps/lulc_2024.png) |

Blue = waterbody · dark green = vegetation · light green = agriculture · red = built-up · tan = bareland

## What this project does

- **Maps** five land cover classes (Waterbody, Vegetation, Agriculture, Built-up, Bareland) for 2000, 2006, 2012, 2018 and 2024
- **Measures** how much area each class gained or lost, and where land moved from one class to another
- **Checks** the classification with a confusion matrix, Overall Accuracy and Kappa
- **Reproduces** every number and chart in this repo from the CSV files in [`data/`](data) with the scripts in [`src/`](src)

**Study area:** parts of Rajshahi, Kushtia, Meherpur, Chuadanga and Jhenaidah districts, about 7,897 km², split by the Ganges (Padma) river.

## Key findings

| Class | 2000 (km²) | 2024 (km²) | Net change | Share of area, 2000 → 2024 |
|---|---:|---:|---:|---|
| Agriculture | 4,136 | 4,886 | **+750 km² (+18%)** | 52.4% → 61.9% |
| Built-up | 322 | 687 | **+365 km² (+113%)** | 4.1% → 8.7% |
| Vegetation | 2,466 | 1,843 | **−623 km² (−25%)** | 31.2% → 23.3% |
| Bareland | 638 | 179 | **−459 km² (−72%)** | 8.1% → 2.3% |
| Waterbody | 334 | 302 | **−32 km² (−9%)** | 4.2% → 3.8% |

![Area of each class, 2000-2024](results/figures/area_trend.png)

- **Agriculture is the main winner and Vegetation the main loser.** The largest single conversion is Vegetation → Agriculture (583 km²), followed by Bareland → Agriculture (390 km²).
- **Built-up area more than doubled**, growing by roughly 90 km² in every six-year interval (about 15 km² per year).
- **Bareland is transient.** Only 10% of the bareland mapped in 2000 was still bareland in 2024, while 93% of agricultural land stayed agricultural. This fits the river's shifting sandbars (chars), which appear, stabilise and get cultivated.
- **Waterbody swings between dates** (182 km² in 2006, 427 km² in 2012), so its small net change hides large fluctuations.

<p>
<img src="results/figures/transition_heatmap.png" alt="Transition matrix heatmap" width="48%">
<img src="results/figures/net_change.png" alt="Net change by class" width="48%">
</p>

## Quick start

```bash
git clone https://github.com/<your-username>/lulc-change-bangladesh-2000-2024.git
cd lulc-change-bangladesh-2000-2024
pip install -r requirements.txt

python src/change_stats.py          # area, share, net change, annual rate
python src/transition_analysis.py   # persistence, gross loss/gain, top conversions
python src/accuracy.py              # producer's / user's accuracy, overall accuracy, Kappa
python src/plot_charts.py           # regenerate all charts
```

Outputs are written to [`results/`](results). Each script also prints a summary and checks its output against the published values in `data/` (differences are at the rounding level, at most 0.03).

## Repository layout

```text
.
├── data/                 Input tables (CSV)
│   ├── area_km2.csv                       class area at each of the five dates
│   ├── area_share_percent_published.csv   published % share per class
│   ├── net_change_published.csv           published net-change table
│   ├── transition_matrix_km2.csv          2000 → 2024 transition matrix
│   ├── confusion_matrix.csv               47 reference points
│   └── class_scheme.csv                   class definitions
├── src/                  Analysis scripts (pandas, matplotlib)
├── results/              Generated tables and charts
│   └── figures/
├── maps/                 Classified LULC maps (2000–2024) and the study area map
└── docs/                 Method, results and background in more detail
```

## Method in brief

1. **Imagery:** Landsat 5 TM (2000, 2006), Landsat 7 ETM+ (2012) and Landsat 8 OLI (2018, 2024) surface reflectance at 30 m, mostly dry-season scenes, processed in Google Earth Engine.
2. **Classification:** supervised Random Forest into five classes, trained on samples digitised from the composites and high-resolution basemaps, then cleaned with a 3×3 majority filter.
3. **Change detection:** post-classification comparison between dates, plus a 2000 → 2024 transition matrix.
4. **Validation:** 47 stratified random reference points checked against high-resolution imagery.

Formulas for every statistic are in [`docs/methodology.md`](docs/methodology.md).

## Accuracy

| Class | Producer's accuracy | User's accuracy |
|---|---:|---:|
| Waterbody | 100.0% | 100.0% |
| Vegetation | 100.0% | 100.0% |
| Agriculture | 90.9% | 71.4% |
| Built-up | 72.7% | 88.9% |
| Bareland | 60.0% | 75.0% |

**Overall Accuracy 87.2% · Kappa 0.84** (N = 47). Full output: [`results/accuracy_summary.csv`](results/accuracy_summary.csv).

## Limitations

- **Five snapshots, not a time series.** Changes that start and finish between dates, such as short-lived chars, are not captured.
- **Small validation sample.** 47 points is enough for an overall picture but gives wide uncertainty for individual classes, especially Bareland (5 reference points).
- **Class confusion.** Agriculture, Built-up and Bareland are the hardest to separate at 30 m (fallow fields look like bare ground, and village edges mix rooftops, yards and fields). Small year-to-year shifts among these three classes should be read with caution.
- **Earth Engine code is not included.** The scripts here start from the classified area, transition and confusion tables; the classification itself was run in Google Earth Engine.

## Documentation

| Page | What's in it |
|---|---|
| [`docs/background.md`](docs/background.md) | Why this area, and the project objectives |
| [`docs/study-area.md`](docs/study-area.md) | Location, landscape and climate |
| [`docs/methodology.md`](docs/methodology.md) | Data, class scheme, classification, accuracy and change formulas |
| [`docs/results.md`](docs/results.md) | Maps, area statistics, accuracy and the transition matrix |
| [`docs/drivers-and-impacts.md`](docs/drivers-and-impacts.md) | Likely causes and consequences of each change, and conclusions |
| [`docs/references.md`](docs/references.md) | Sources |

## License

[MIT](LICENSE) © 2026 Ashik Abdullah Chowdhury

Originally developed as coursework for *GIS in Natural Resource Management* (FOR 508) at the Institute of Forestry and Environmental Sciences, University of Chittagong.

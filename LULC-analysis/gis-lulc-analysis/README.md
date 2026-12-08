# Land Use / Land Cover Change Analysis, 2000–2024

**A multi-temporal remote sensing and GIS-based assessment of a Ganges–Padma floodplain study area in south-western Bangladesh.**

Term paper for *GIS in Natural Resource Management* (FOR 508), Institute of Forestry and Environmental Sciences, University of Chittagong.
Author: Ashik Abdullah Chowdhury · Supervisor: Dr. M. M. Abdullah Al Mamun · Submitted: 31 August 2026

The paper is split into one file per section so each part can be read, cited and edited on its own. Tables are also provided as CSV files and figures as image files.

## At a glance

- **Study area:** parts of Rajshahi, Kushtia, Meherpur, Chuadanga and Jhenaidah districts, about 7,897 km²
- **Data:** Landsat 5 TM (2000, 2006), Landsat 7 ETM+ (2012), Landsat 8 OLI (2018, 2024); 30 m surface reflectance; Google Earth Engine
- **Method:** supervised Random Forest classification into five classes (Waterbody, Vegetation, Agriculture, Built-up, Bareland), then post-classification comparison
- **Accuracy:** Overall Accuracy 87.2 %, Kappa 0.84 (47 stratified random reference points)
- **Key results (2000 → 2024):** Agriculture +749.70 km², Built-up +364.68 km² (+113 %), Vegetation −623.36 km², Bareland −459.38 km²

## Contents

- [Abstract](paper/00-abstract.md)
- [1. Introduction](paper/01-introduction.md)
- [2. Study Area](paper/02-study-area.md)
- **3. Data and Methodology**
  - [3.1 Satellite Data](paper/03-data-and-methodology/01-satellite-data.md)
  - [3.2 LULC Classification Scheme](paper/03-data-and-methodology/02-lulc-classification-scheme.md)
  - [3.3 Classification Method](paper/03-data-and-methodology/03-classification-method.md)
  - [3.4 Accuracy Assessment](paper/03-data-and-methodology/04-accuracy-assessment.md)
  - [3.5 Change Detection Method](paper/03-data-and-methodology/05-change-detection-method.md)
  - [3.6 Land Use Transition Matrix Construction](paper/03-data-and-methodology/06-land-use-transition-matrix-construction.md)
- **4. Results and Discussion**
  - [4.1 LULC Maps, 2000–2024](paper/04-results-and-discussion/01-lulc-maps-2000-2024.md)
  - [4.2 Area Statistics and Class-wise Change](paper/04-results-and-discussion/02-area-statistics-and-class-wise-change.md)
  - [4.3 Overall Change Analysis, 2000–2024](paper/04-results-and-discussion/03-overall-change-analysis-2000-2024.md)
  - [4.4 Classification Accuracy Assessment](paper/04-results-and-discussion/04-classification-accuracy-assessment.md)
  - [4.5 Land Use Transition Matrix, 2000–2024](paper/04-results-and-discussion/05-land-use-transition-matrix-2000-2024.md)
- **5. Major LULC Changes: Causes and Consequences**
  - [5.1 Expansion of Agricultural Land](paper/05-causes-and-consequences/01-expansion-of-agricultural-land.md)
  - [5.2 Growth of Built-up Area](paper/05-causes-and-consequences/02-growth-of-built-up-area.md)
  - [5.3 Decline of Natural Vegetation](paper/05-causes-and-consequences/03-decline-of-natural-vegetation.md)
  - [5.4 Char Land and Bareland Dynamics](paper/05-causes-and-consequences/04-char-land-and-bareland-dynamics.md)
  - [5.5 Waterbody Fluctuation](paper/05-causes-and-consequences/05-waterbody-fluctuation.md)
- [6. Conclusion](paper/06-conclusion.md)
- [References](paper/07-references.md)

## Data

| File | Table in the paper |
|------|--------------------|
| [`data/table-3-1-classification-scheme.csv`](data/table-3-1-classification-scheme.csv) | Table 3.1 LULC classification scheme |
| [`data/table-4-1-area-km2.csv`](data/table-4-1-area-km2.csv) | Table 4.1 Area (km²) of each class, 2000–2024 |
| [`data/table-4-2-area-percent.csv`](data/table-4-2-area-percent.csv) | Table 4.2 Percentage share of each class |
| [`data/table-4-3-net-change.csv`](data/table-4-3-net-change.csv) | Table 4.3 Net and annual rate of change |
| [`data/table-4-4-confusion-matrix.csv`](data/table-4-4-confusion-matrix.csv) | Table 4.4 Confusion matrix and accuracy |
| [`data/table-4-5-transition-matrix.csv`](data/table-4-5-transition-matrix.csv) | Table 4.5 Transition matrix (km²), 2000 → 2024 |

## Figures

| File | Figure in the paper |
|------|---------------------|
| [`figures/fig-2-1-study-area.png`](figures/fig-2-1-study-area.png) | Figure 2.1 Study area |
| `figures/fig-4-1a` … `fig-4-1e` | Figure 4.1 Classified LULC maps (2000, 2006, 2012, 2018, 2024) |
| [`figures/fig-4-2-area-trend.png`](figures/fig-4-2-area-trend.png) | Figure 4.2 Area trend of each class |

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Ashik Abdullah Chowdhury.

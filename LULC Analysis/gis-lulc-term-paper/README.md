# LULC Change Analysis, 2000–2024

GIS term paper on land use / land cover (LULC) change in a Ganges–Padma floodplain study area in western Bangladesh (Rajshahi, Kushtia, Meherpur, Chuadanga and Jhenaidah segments), 2000–2024.

## Summary

- **Data:** Landsat 5 TM (2000, 2006), Landsat 7 ETM+ (2012), Landsat 8 OLI (2018, 2024), 30 m surface reflectance
- **Platform:** Google Earth Engine
- **Method:** Supervised Random Forest classification of five classes (Waterbody, Vegetation, Agriculture, Built-up, Bareland), followed by post-classification comparison
- **Accuracy:** Overall Accuracy 87.2 %, Kappa 0.84 (47 stratified random reference points)
- **Outputs:** class-wise area statistics, net and annual change, and a 2000→2024 land use transition matrix

## Repository contents

| Path | Description |
|------|-------------|
| `GIS_Term_Paper.docx` | Full term paper (Word) |
| `GIS_Term_Paper.pdf` | PDF copy of the paper |
| `data/transition_matrix_2000_2024.csv` | Transition matrix (km²), rows = 2000 class, columns = 2024 class |

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Ashik Abdullah Chowdhury.

## Citation

If you use the figures or tables, please cite the paper and the sources listed in its References section.

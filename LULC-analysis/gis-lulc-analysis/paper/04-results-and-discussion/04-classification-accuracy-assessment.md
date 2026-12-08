# 4.4 Classification Accuracy Assessment

The reliability of any LULC change analysis rests on the accuracy of the individual classifications that feed into it, so an independent error analysis was carried out using 47 stratified random reference points checked against high-resolution basemap imagery. The resulting confusion matrix is presented in Table 4.4.

| **Reference \\ Classified** | **Waterbody** | **Vegetation** | **Agriculture** | **Built-up** | **Bareland** | **Row Total** | **Producer's Acc. (%)** |
|-----------------------------|---------------|----------------|-----------------|--------------|--------------|---------------|-------------------------|
| **Waterbody**               | 11            | 0              | 0               | 0            | 0            | 11            | 100.0                   |
| **Vegetation**              | 0             | 9              | 0               | 0            | 0            | 9             | 100.0                   |
| **Agriculture**             | 0             | 0              | 10              | 0            | 1            | 11            | 90.9                    |
| **Built-up**                | 0             | 0              | 3               | 8            | 0            | 11            | 72.7                    |
| **Bareland**                | 0             | 0              | 1               | 1            | 3            | 5             | 60.0                    |
| **Column Total**            | 11            | 9              | 14              | 9            | 4            | **47**        |                         |
| **User's Accuracy (%)**     | 100.0         | 100.0          | 71.4            | 88.9         | 75.0         |               | **OA = 87.23%**         |

*Table 4.4 Confusion matrix and accuracy assessment. Rows show the reference (ground-truth) class; columns show the class assigned by the classifier.*

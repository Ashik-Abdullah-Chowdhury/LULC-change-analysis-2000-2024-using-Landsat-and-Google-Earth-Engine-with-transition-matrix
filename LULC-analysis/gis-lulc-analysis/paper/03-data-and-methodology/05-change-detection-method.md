# 3.5 Change Detection Method

Post-classification comparison was used to detect change, since it is the most straightforward and interpretable method when more than two dates are involved and each date has been independently classified and validated (Lu et al., 2004). For every reference year, the area (in hectares, converted here to square kilometres) of each LULC class was computed by summing classified pixels, and both the net change and the percentage change relative to the 2000 baseline were calculated. An average annual rate of change was also derived by dividing the 24-year net change by 24, to give a simple, interpretable measure of the pace of transformation for each class.

Formally, the area of each class was obtained by counting classified pixels and converting to ground area, and the percentage share and annual rate of change were derived from that area as follows:

$$
\text{Area}_i\,(\text{km}^2) = n_i \times \frac{30 \times 30}{1{,}000{,}000}
$$

$$
\text{Percentage}_i\,(\%) = \frac{\text{Area}_i}{\text{Area}_{total}} \times 100
$$

$$
\text{Net change}_i\,(\%) = \frac{\text{Area}_{i,2024} - \text{Area}_{i,2000}}{\text{Area}_{i,2000}} \times 100
$$

$$
\text{Annual rate}_i\,(\text{km}^2/\text{yr}) = \frac{\text{Area}_{i,2024} - \text{Area}_{i,2000}}{24}
$$

where *n<sub>i</sub>* is the number of 30 m × 30 m pixels assigned to class *i* in a given reference year and *Area<sub>total</sub>* is the total classified area of the study area (≈ 7,896.85 km², Table 4.1). These four quantities are what populate Tables 4.1 through 4.3.

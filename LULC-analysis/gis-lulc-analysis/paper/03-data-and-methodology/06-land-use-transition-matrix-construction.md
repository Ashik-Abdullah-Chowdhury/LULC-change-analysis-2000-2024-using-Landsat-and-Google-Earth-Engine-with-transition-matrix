# 3.6 Land Use Transition Matrix Construction

The land use transition matrix presented in Section 4.5 was constructed by cross-tabulating, for every classified pixel, the class assigned at the 2000 baseline against the class assigned in the final 2024 classification. Formally, for two classification dates the transition matrix *C* is a *k* × *k* matrix (*k* = 5 classes here) whose element *C<sub>ij</sub>* gives the area classified as class *i* in 2000 that was reclassified as class *j* in 2024:

$$
C_{ij} = \sum_p \left[\text{class}_{2000}(p) = i \cap \text{class}_{2024}(p) = j\right] \times A_p
$$

where the summation runs over every classified pixel *p* in the study area and *A<sub>p</sub>* is the ground area represented by one pixel (0.09 km² at the 30 m Landsat resolution used here). The row totals *R<sub>i</sub>* = Σ*<sub>j</sub> C<sub>ij</sub>* recover the 2000 class-wise area, and the column totals *R′<sub>j</sub>* = Σ*<sub>i</sub> C<sub>ij</sub>* recover the 2024 class-wise area; both totals were cross-checked against the independently tabulated areas in Table 4.1. Three further quantities were derived from the diagonal and marginal totals of *C* for each class *i*:

$$
\text{Persistence}_i\,(\%) = \frac{C_{ii}}{R_i} \times 100
$$

$$
\text{Gross loss}_i = R_i - C_{ii}
$$

$$
\text{Gross gain}_i = R'_i - C_{ii}
$$

$$
\text{Net change}_i = \text{Gross gain}_i - \text{Gross loss}_i = R'_i - R_i
$$

Persistence<sub>i</sub> is the diagonal shading used in Table 4.5; Gross loss and Gross gain decompose the net-change figures already reported in Table 4.3 into the underlying two-way flows, and Net change<sub>i</sub> reproduces those Table 4.3 values exactly, providing an internal consistency check between the two tables.

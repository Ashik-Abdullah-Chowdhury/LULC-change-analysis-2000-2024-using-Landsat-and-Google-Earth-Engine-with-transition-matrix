# Methodology

## Satellite Data

Multi-temporal, cloud-free (or near cloud-free) Landsat surface reflectance imagery was used for the five reference years: Landsat 5 TM imagery for 2000 and 2006, Landsat 7 ETM+ imagery for 2012, and Landsat 8 OLI imagery for 2018 and 2024, all at 30 m spatial resolution. Dry-season (winter) scenes were preferentially selected for each year to minimise cloud cover and to keep phenological conditions broadly comparable across dates, since crop and vegetation reflectance can otherwise differ considerably between wet- and dry-season acquisitions. All imagery was atmospherically corrected surface reflectance product, accessed and processed through the Google Earth Engine (GEE) cloud platform, which also provided the composites, cloud masking and the platform on which the classification was run (Gorelick et al., 2017).

## LULC Classification Scheme

Five mutually exclusive classes were adopted for this study, chosen to be broad enough to be reliably separable from medium-resolution Landsat imagery yet detailed enough to capture the changes of most practical interest in this landscape. The scheme is summarised below.

| **Class**   | **Description**                                                           | **Typical surface features**                                      |
|-------------|---------------------------------------------------------------------------|-------------------------------------------------------------------|
| Waterbody   | Rivers, khals, ponds, oxbow lakes and seasonal char-side channels         | Padma (Ganges), Garai/Mathabhanga channels, beels, ponds          |
| Vegetation  | Natural or semi-natural tree cover, riverine forest and dense shrub       | Village groves, riverine forest patches, char vegetation          |
| Agriculture | Cropland under cultivation, including fallow fields in the growing season | Rice, jute, wheat, vegetable and orchard plots                    |
| Built-up    | Human settlement and infrastructure                                       | Homesteads, roads, markets, brick kilns, industrial sheds         |
| Bareland    | Exposed soil or sand without vegetation or crop cover                     | Newly emerged char/sandbars, fallow dry-season land, eroded banks |

*LULC classification scheme adopted for this study.*

## Classification Method

A supervised classification approach was adopted for each reference year independently. Training samples were collected for each of the five classes by visual interpretation of the Landsat composites together with reference to higher-resolution imagery (Google Satellite/Google Earth basemaps) for guidance, and a Random Forest classifier (Breiman, 2001) was trained and applied within Google Earth Engine to assign every pixel in the study area to one of the five LULC classes. Random Forest was chosen because it is comparatively robust to the moderate spectral overlap between classes such as bareland, fallow agriculture and built-up, which are difficult to separate using simpler methods such as maximum likelihood classification. After classification, a majority (mode) filter of 3×3 pixels was applied to reduce salt-and-pepper noise, and the resulting rasters were converted to the class-wise area statistics presented in the [results](results.md).

## Accuracy Assessment

Four standard accuracy measures were computed from the resulting confusion matrix (Congalton & Green, 2008), in which rows hold the reference (ground-truth) class and columns hold the class assigned by the classifier:

$$
\text{Producer's Accuracy}_i\,(\%) = \frac{n_{ii}}{\text{Row total}_i} \times 100
$$

$$
\text{User's Accuracy}_j\,(\%) = \frac{n_{jj}}{\text{Column total}_j} \times 100
$$

$$
\text{Overall Accuracy}\,(\%) = \frac{\sum_i n_{ii}}{N} \times 100
$$

$$
\kappa = \frac{N\sum_i n_{ii} - \sum_i \left(\text{Row total}_i \times \text{Column total}_i\right)}{N^2 - \sum_i \left(\text{Row total}_i \times \text{Column total}_i\right)}
$$

where *n<sub>ii</sub>* is the diagonal entry (correctly classified reference points) for class *i* and *N* = 47 is the total number of independent reference points. Producer’s Accuracy expresses reliability from the map-maker’s perspective (of the reference points that truly belong to class *i*, how many were labelled correctly), User’s Accuracy expresses it from the map user’s perspective (of the points labelled class *j* on the map, how many are correct on the ground), and the Kappa coefficient *κ* adjusts the overall agreement for the agreement expected by chance, following (Landis & Koch, 1977).

## Change Detection Method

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

where *n<sub>i</sub>* is the number of 30 m × 30 m pixels assigned to class *i* in a given reference year and *Area<sub>total</sub>* is the total classified area of the study area (≈ 7,896.85 km², the area table). These four quantities are what populate the area, percentage-share and net-change tables.

## Land Use Transition Matrix Construction

The land use transition matrix presented in the [results](results.md#land-use-transition-matrix-20002024) was constructed by cross-tabulating, for every classified pixel, the class assigned at the 2000 baseline against the class assigned in the final 2024 classification. Formally, for two classification dates the transition matrix *C* is a *k* × *k* matrix (*k* = 5 classes here) whose element *C<sub>ij</sub>* gives the area classified as class *i* in 2000 that was reclassified as class *j* in 2024:

$$
C_{ij} = \sum_p \left[\text{class}_{2000}(p) = i \cap \text{class}_{2024}(p) = j\right] \times A_p
$$

where the summation runs over every classified pixel *p* in the study area and *A<sub>p</sub>* is the ground area represented by one pixel (0.09 km² at the 30 m Landsat resolution used here). The row totals *R<sub>i</sub>* = Σ*<sub>j</sub> C<sub>ij</sub>* recover the 2000 class-wise area, and the column totals *R′<sub>j</sub>* = Σ*<sub>i</sub> C<sub>ij</sub>* recover the 2024 class-wise area; both totals were cross-checked against the independently tabulated areas in the area table. Three further quantities were derived from the diagonal and marginal totals of *C* for each class *i*:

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

Persistence<sub>i</sub> is the diagonal shading used in the transition matrix; Gross loss and Gross gain decompose the net-change figures already reported in the [results](results.md#overall-change-analysis-20002024) into the underlying two-way flows, and Net change<sub>i</sub> reproduces those the net-change table values exactly, providing an internal consistency check between the two tables.

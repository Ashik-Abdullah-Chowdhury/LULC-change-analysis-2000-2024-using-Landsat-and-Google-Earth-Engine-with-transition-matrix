# 3.4 Accuracy Assessment

Four standard accuracy measures were computed from the resulting confusion matrix (Congalton & Green, 2008), in which rows hold the reference (ground-truth) class and columns hold the class assigned by the classifier (Table 4.4):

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

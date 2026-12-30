# v230 specification changes

1. The two endpoints of a dimension-1 common segment are recorded in
   lexicographic order of their exact rational coordinates (x, then y,
   then z). Reason: record reproducibility; the same geometric segment
   must always yield the same endpoint order.
2. Endpoint ordering is independent of triangle-pair order; swapping
   the pair swaps each ordered pair's sides only.
Existing classes, endpoint attributes, and the seven pairs are
unchanged. No shape, classifier, or existing record was changed.

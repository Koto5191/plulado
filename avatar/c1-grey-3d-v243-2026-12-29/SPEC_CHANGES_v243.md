# v243 changes

- No specification text change.
- Added `priority437_bary_rederive.py`: re-derives midpoint barycentric coefficients from OBJ vertex coordinates and the exact rational midpoint (verified as the endpoint average), using own exact Gram/Cramer arithmetic, and compares all 14 coefficient sets with the saved v241 values.
- Automatic check: face/vertex correspondence, midpoint equals endpoint average, all coefficients positive, sum exactly 1, exact match with saved values.
- Individual audit: correspondence of the geometric records themselves remains as previously audited in v224/v225.
- No shape, classifier, checker, specification, or existing-record change. No reclassification; neither label declared correct; 7 mismatches not resolved; formal adoption pending.

# Remaining audit scope v250

A03 (dimension 1 endpoint attribute 25 combinations) independent recheck.

- Input coordinates: the 21 realizable examples' coordinates are recorded in the v234 script `priority428_endpoint_combinations.py`; `priority428-endpoint-combinations.csv` itself contains no coordinates, only status and evidence strings. Coordinates were transcribed as input data; all geometry was recomputed by `priority443_dimension1_recheck.py` without reusing classifier/checker/earlier verification functions, using exact Fraction arithmetic.
- 21 realizable: dimension 1, lexicographic (x,y,z) endpoints, endpoint attributes, and A/B swap (attributes exchange sides, endpoint order unchanged) all exact; evidence strings match the existing CSV exactly. Automatic.
- 4 impossible (interior/interior, interior/segment_interior, segment_interior/interior, segment_interior/segment_interior): individually reviewed by extension contradiction; absence of examples is not the basis. Individual audit.
- Unverified remainder: configurations outside these 25 endpoint-attribute combinations, whole-model safety/cause/intent/repair, and formal adoption remain unverified/held. Seven label mismatches remain unresolved.

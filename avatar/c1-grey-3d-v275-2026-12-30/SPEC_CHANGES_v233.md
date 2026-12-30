# v233 changes

No specification text change. The 26 coverage cases now carry rational
vertex coordinates for both triangles (priority427-coverage-coordinates.csv).
C25 is reconstituted as a non-coplanar point case (vertex in the other
triangle interior, dimension 0). Each determined case is recomputed from
coordinates by an independent exact procedure (candidate vertices from
vertex containment, segment-plane and segment-segment intersections;
affine rank for dimension; barycentric/segment position attributes;
lexicographic endpoint order) and asserted against the recorded
expectation. Three specification-impossible combinations remain separate.
Combinations not covered: dimension-2 with degenerate side (impossible),
point_itself in dimension 1/2 (impossible), and exhaustive endpoint
attribute pairings beyond the listed cases. Existing classes and the
seven pairs are unchanged. No shape, classifier, or existing record was
changed.

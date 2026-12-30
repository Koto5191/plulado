# v236 changes

No specification text change. Dimension-0 combinations resolved:
33 of 36 ordered pairs have rational-coordinate examples verified by
classifier-independent exact geometry (dimension 0 and both position
attributes). Three are geometrically impossible for a point-only
common part: interior/interior, interior/edge, edge/interior.
Reason: if the common point is interior to one triangle, the other
triangle near an interior or edge point contains a segment of the
first triangle's plane through that point (for edge, the intersection
of the second triangle with the first plane near the point is a
segment starting at the point), so the common part has positive
length or area, not a single point. No realizable_or_undecided
dimension-0 combinations remain. Dimension-1 table, v233 cases and
seven pairs unchanged. No shape, classifier, or existing record was
changed.

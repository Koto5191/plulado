# v228 specification changes

1. Dimension-1 relative-interior positions involving a degenerate
   triangle are defined as ordered pairs of each side's own attribute:
   `segment_interior/interior`, `segment_interior/boundary`, and
   `segment_interior/segment_interior` (with mirror orderings).
   Reason: the three non-degenerate classes do not cover a degenerate
   side, whose position is `segment_interior`.
2. Dimension 0 uses the same per-side attribute system, including
   `segment_interior`, `segment_endpoint`, and `point_itself`.
   Reason: consistency between dimension 0 and dimension 1 records.
The non-degenerate three classes and the seven pairs (dimension 1,
interior/interior) are unchanged. No shape, classifier, or existing
record was changed.

# Triangle-pair common-part classification specification (v239)

This specification classifies the common part (set intersection) of two
triangles by its dimension and by the position of its relative interior.
It does not adopt either existing classifier as correct, does not rename
existing records, and does not decide cause, intent, repair, safety, or
formal adoption.

## Definitions

For a non-degenerate triangle T, the interior is the set of points whose
barycentric coordinates relative to T are all strictly positive. The
boundary is the set of points of T with at least one barycentric
coordinate equal to zero: an edge when exactly one coordinate is zero, a
vertex when exactly two are zero.

A degenerate triangle has empty two-dimensional interior and is recorded
with the separate attribute `degenerate_involved`. Its own position
attribute is distinct from interior/edge/vertex and is never mixed with
them in one field:
- collinear vertices: the triangle is a segment; positions on it are
  `segment_interior` (relative interior of that segment) or
  `segment_endpoint`;
- all vertices coincident: the triangle is a point; the only position
  is `point_itself`.
The common part is still classified by the dimension rules below.

The common part C of triangles A and B is classified first by dimension:

- Dimension -1: C is empty. No common point.
- Dimension 0: C is a single point.
- Dimension 1: C is a segment of positive length.
- Dimension 2: C has positive area. This requires both triangles to be
  non-degenerate and coplanar; if either triangle is degenerate the
  common part has dimension at most 1. The overlap region is a convex
  polygon.

For dimension 1, the relative interior of the segment (the segment minus
its two endpoints) has a constant position type in each triangle except
possibly at isolated points; the classification uses the position of the
segment midpoint, which lies in the relative interior:

- `interior/interior`: relative interior in the interior of both.
- `interior/boundary`: relative interior in the interior of one and on
  the boundary of the other.
- `boundary/boundary`: relative interior on the boundary of both
  (for example a shared edge portion).

When a degenerate triangle is involved in a dimension-1 common part, the
relative-interior position is recorded as the ordered pair of each side's
own position attribute, without forcing it into the three non-degenerate
classes above:
- `segment_interior/interior`: degenerate side segment interior,
  non-degenerate side interior;
- `segment_interior/boundary`: degenerate side segment interior,
  non-degenerate side boundary;
- `segment_interior/segment_interior`: both sides degenerate segments.
The order follows the triangle order of the pair, so
`interior/segment_interior` and `boundary/segment_interior` are the
mirror records. A dimension-1 common part cannot involve a
`point_itself` side. For dimension 0 the same per-side attribute system
applies: interior, edge, vertex, `segment_interior`,
`segment_endpoint`, or `point_itself` per side.

Endpoint positions are a separate attribute, recorded per endpoint as
an ordered pair following the triangle order of the pair, each side in
its own attribute system: interior, edge, or vertex for a non-degenerate
triangle; `segment_interior` or `segment_endpoint` for a degenerate
segment triangle, where `segment_endpoint` means the common segment's
endpoint coincides with an endpoint of the degenerate triangle's segment
(for example when the common part is the whole degenerate segment), and
`segment_interior` means it lies strictly inside that segment. A
`point_itself` side cannot occur in dimension 1. The two endpoints of a
common segment are recorded in lexicographic order of their exact
rational coordinates (x, then y, then z); this endpoint ordering rule is
independent of the triangle-pair order, so the same geometric segment
always yields the same endpoint order, and swapping the triangle pair
only swaps each ordered pair's sides without changing which endpoint is
first. Endpoint position does not
change the dimension or the relative-interior class: a dimension-1
segment with relative interior in both interiors remains
`interior/interior` even when both endpoints lie on boundaries.

For dimension 0, the single point's position in each triangle
(interior, edge, vertex, or the degenerate position attribute) is
recorded as its attribute. For dimension 2, the attributes are the
overlap polygon vertices in order and the unsigned area of the overlap
polygon (a non-negative exact rational when the vertices are rational);
no signed-area convention is used. The relative interior of the overlap
lies in both interiors, since dimension 2 requires both triangles
non-degenerate.

Coplanar pairs follow the same dimension rules in their common plane:
empty, point, segment, or area. Non-coplanar pairs cannot have
dimension 2.

## Correspondence with existing classifiers

The main classifier (`priority413_exact_intersection`) reports
`proper_crossing` only when an edge of one triangle pierces the interior
of the other. It therefore reports dimension-1 `interior/interior`
segments whose endpoints are all on boundaries as `touching_only`,
because no edge pierces an interior. Its `touching_only` label covers
dimension 0, dimension 1 `boundary/boundary`, dimension 1
`interior/boundary`, and the boundary-endpoint dimension 1
`interior/interior` case, without distinguishing them.

The checker (`priority413_exact_intersection_check`) reports
`proper_crossing` when the overlap segment midpoint is barycentric
interior in both triangles, which corresponds to dimension 1
`interior/interior`. Its `touching_only` covers the remaining
non-empty cases it detects, and `coplanar_overlap` corresponds to
dimension 2. Neither label set is adopted here as the formal naming.

## The seven v223 disagreement pairs

All seven pairs are dimension 1, `interior/interior`, with positive
length, midpoint interior to both triangles, and endpoints on edge or
vertex of both triangles (see `priority420-seven-pairs-mapping.csv`).
Under this specification they are not point contact and not
boundary-only contact. Their existing labels remain main
`touching_only` and checker `proper_crossing` in existing records.

## Unresolved items

- Formal naming of each class and whether either existing label set is
  adopted, renamed, or replaced.
- Whether the main classifier should be extended, replaced, or kept as
  an edge-piercing test under a different name.
- Classification coverage beyond the audited scopes: main/non-main
  (v218), main/main and non-main/non-main candidates (v223), and the
  seven pairs (v224-v225). Pairs outside candidate sets are
  dimension -1 by the AABB argument recorded in v218/v223.
- Degenerate-triangle classification completeness for arbitrary
  directions; v219 covers 18 synthetic cases only.
- Cause, design intent, repair direction, whole-model geometric safety,
  and formal adoption of the model.

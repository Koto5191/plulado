# Triangle-pair common-part classification specification (v226)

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
vertex when exactly two are zero. A degenerate triangle (collinear or
coincident vertices) has empty two-dimensional interior; it is recorded
with the separate attribute `degenerate_involved`, and its common part is
classified by the same dimension rules applied to the segment or point it
actually is.

The common part C of triangles A and B is classified first by dimension:

- Dimension -1: C is empty. No common point.
- Dimension 0: C is a single point.
- Dimension 1: C is a segment of positive length.
- Dimension 2: C has positive area. This requires coplanar triangles
  (or a degenerate case recorded separately); the overlap region is a
  convex polygon.

For dimension 1, the relative interior of the segment (the segment minus
its two endpoints) has a constant position type in each triangle except
possibly at isolated points; the classification uses the position of the
segment midpoint, which lies in the relative interior:

- `interior/interior`: relative interior in the interior of both.
- `interior/boundary`: relative interior in the interior of one and on
  the boundary of the other.
- `boundary/boundary`: relative interior on the boundary of both
  (for example a shared edge portion).

Endpoint positions are a separate attribute, recorded per endpoint and
per triangle as interior, edge, or vertex. Endpoint position does not
change the dimension or the relative-interior class: a dimension-1
segment with relative interior in both interiors remains
`interior/interior` even when both endpoints lie on boundaries.

For dimension 0, the single point's position in each triangle
(interior, edge, vertex) is recorded as its attribute. For dimension 2,
the overlap polygon's vertices and area sign are the attributes; the
relative interior of the overlap lies in both interiors unless one
triangle is degenerate.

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
  seven pairs (v224-v226). Pairs outside candidate sets are
  dimension -1 by the AABB argument recorded in v218/v223.
- Degenerate-triangle classification completeness for arbitrary
  directions; v219 covers 18 synthetic cases only.
- Cause, design intent, repair direction, whole-model geometric safety,
  and formal adoption of the model.

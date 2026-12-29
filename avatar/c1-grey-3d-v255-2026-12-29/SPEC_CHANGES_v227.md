# v227 specification changes

1. Degenerate-triangle position attribute: defined separately from
   interior/edge/vertex as `segment_interior` / `segment_endpoint` for
   collinear vertices and `point_itself` for coincident vertices.
   Reason: interior/boundary of a non-degenerate triangle does not
   apply to a segment or point, and mixing the systems in one field
   would be ambiguous.
2. Dimension 2 condition: stated to require both triangles
   non-degenerate and coplanar; with either degenerate, dimension is
   at most 1. Reason: the previous wording could be read as allowing
   a degenerate dimension-2 case.
3. Area attribute: defined as the unsigned area of the overlap polygon
   with vertices in order; no signed-area convention. Reason: "area
   sign" was undefined.
The seven pairs remain dimension 1, interior/interior, unchanged.
No shape, classifier, or existing record was changed.

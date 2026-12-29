# v229 specification changes

1. Dimension-1 endpoint positions are recorded as ordered pairs, each
   side in its own attribute system. Reason: the previous definition
   limited endpoints to interior/edge/vertex, which cannot express a
   degenerate side.
2. Degenerate-side endpoints are `segment_endpoint` when they coincide
   with the degenerate segment's endpoint (for example the common part
   is the whole degenerate segment) and `segment_interior` when strictly
   inside it. Non-degenerate interior/edge/vertex is unchanged.
The non-degenerate classes and the seven pairs are unchanged. No shape,
classifier, or existing record was changed.

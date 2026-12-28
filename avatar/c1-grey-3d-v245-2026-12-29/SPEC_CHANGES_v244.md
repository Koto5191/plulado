# v244 changes

- No specification text change.
- Added `priority438_endpoint_rederive.py`: re-derives common-segment endpoints from OBJ triangles alone, by exact rational edge/plane intersections kept when inside both triangles, without using saved endpoint coordinates as input.
- Automatic check: face/vertex correspondence, exactly two endpoints, exact match with saved endpoints and midpoint, barycentric coefficients match v243 rederived values.
- No shape, classifier, checker, specification, or existing-record change. No reclassification; neither label declared correct; 7 mismatches not resolved; formal adoption pending.

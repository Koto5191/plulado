# C1 grey 3D model v86 (2026-12-24)
OBJ identical to v85. Main f.max()<11205, 22406 faces.
Face/vertex numbers 0-based. Run python3 audit_shared.py here.
Shared1 110414, shared2 33609.
Known 9 segments are confirmed records; they do not mean
exhaustive search beyond shared parts is complete.
Exhaustiveness beyond known 9, coplanar overlap, and
endpoint-only contact remain unconfirmed. No shape change.
Non-shared candidate method: grid 0.1, AABB registration,
1035920 candidates, segment-triangle both directions.
Detected 9. Coplanar/endpoint separate unconfirmed.
Run python3 check_intersections.py (numpy) here.
Pairs sharing 1 or 2 vertices are excluded from intersection test.
Main 22406 = torso/head/arms; other 15168 = hands/legs/feet/face.
Zero-area 656 outside main, A0 B656 C0. Epsilon 1e-12.
Epsilon 1e-12 only for determinant. Run python3 check_zero.py.
Zero causes A duplicate index, B duplicate coords, C collinear.
Run python3 check_zero_causes.py. Face/vertex 0-based.
B: distinct indices, only 2 distinct coords. Strict area==0,
no epsilon. Epsilon 1e-12 only intersection determinant.
Scripts need numpy.
Shared1 110414 and shared2 33609 geometry beyond shared
part: unconfirmed. Coplanar/endpoint unconfirmed.
Shared1 opposite-edge test hits 8 pairs. Coplanar/endpoint
unconfirmed. Run python3 check_shared1.py (numpy).
Shared1 8 detail t/u/v/w/XYZ in shared1-detail.txt.
All barycentric >0: interior. Epsilon 1e-12 determinant.
Shared2 33609: coplanar(dist<1e-9) 95, same-side 0.
Run python3 check_shared2.py (numpy).
Shared1 coplanar(dist<1e-9) 4278, 2D overlap area>1e-12: 0.
Run python3 check_shared1_coplanar.py (numpy).
Shared1 extra contacts (vertex/edge/line/endpoint):
unconfirmed. Known 8 interior intersections retained.
Coplanar 4278 boundary contact beyond shared vertex:
unconfirmed. Area overlap 0 retained separately.
Boundary contacts: unconfirmed, CSV header only.
Boundary segment intersections beyond shared vertex: 0.
Collinear overlap unconfirmed. Run check_shared1_boundary.py.
Collinear candidates 0, overlap 0, endpoint 0.
Run python3 check_collinear.py (numpy).
3D collinear all shared1: overlap 0 endpoint 0 (El aux).
True 3D collinear all shared1: overlap 0 endpoint 0.
Run python3 check_collinear3d.py (numpy).
Normalized tolerance, log saved collinear3d.log.
Normalized cross/lengths, actual stdout log.
Non-main 15168 inspection: unconfirmed.
All 37574 faces inspection: unconfirmed.
All faces audit unconfirmed.
Non-main audit unconfirmed.
All-shared audit: main shared1 110414 shared2 33609; nonmain shared1 65904 shared2 22416; all shared1 176318 shared2 56025. Cross shared pairs 0 by sum. Intersection/contact beyond shared still unconfirmed.
Zero locations: hand96x2 leg64x2 foot96x2 face144 total656 intent unconfirmed.
Dup coords 20 groups, 656 verts involved, pole-like pattern, intent unconfirmed.
Dup map csv with all vertices and zero faces per group. Intent unconfirmed.
Nonmain shared1 opposite-edge hits recorded in log. Coplanar/endpoint unconfirmed.
Full 44 hits in nonmain-shared1-hits.csv. Interior/boundary unconfirmed.
44 classified: duplicate-coordinate-edge42 boundary-segment2 interior0 (El analysis).
Auto classify by coordinate match. Interior0.
Detail t/u/v/w/xyz for 44. Tolerances separate, unconfirmed scope remains.
Nonmain shared2 coplanar recorded.
Corrected: normal coplanar120 same0 zero-involved1312.
Nonmain shared1 coplanar recorded, overlap unconfirmed.
Nonmain nonshared recorded.
Hits CSV all 2343, zero/nonzero and coord matches classified.
409 priority subset extracted.
409 detail xyz/dir/edge/t/u/v.
All edges, no break.
815 detection records, w/min/boundary added, boundary7.
Script regenerates 13 cols, boundary min_bary<1e-8.

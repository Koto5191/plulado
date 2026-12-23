# C1 grey 3D model v32 (2026-12-24)
OBJ identical to v31. Main mesh: faces with f.max()<11205
(main component vertices 0-11204), 22406 faces.
Grid 0.1 model units, AABB registration, duplicate set removal,
candidates 1035920, shared-vertex pairs excluded.
Face numbers 0-based, face1<face2. epsilon 1e-12 on |det|,
barycentric u,v in [0,1], u+v<=1, 0<t<1.
Region A face1>10000 (8), Region B 503-975 (1).
Run: python3 check_intersections.py (numpy required, same folder).
Coplanar/endpoint/vertex-sharing unconfirmed. No shape change.

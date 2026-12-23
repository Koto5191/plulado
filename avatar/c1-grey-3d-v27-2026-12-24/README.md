# C1 grey 3D model v27 (2026-12-24)
OBJ identical to v26. Numbers 0-based.
Each face normal unit-normalized. If dot(n1,n2)<0 then n2=-n2.
Projection plane normal = normalized sum of sign-aligned normals.
X = shared edge direction normalized. Y = plane normal cross X.
Orthographic projection onto that plane.
Overlap = intersection area of two 2D projected triangles.
Rate = overlap/smaller projected area*100, rounded 2dp.
3D self-intersection unconfirmed. Outside-scope 8 separate. No fix.

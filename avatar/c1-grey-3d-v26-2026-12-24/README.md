# C1 grey 3D model v26 (2026-12-24)
OBJ identical to v25. Numbers 0-based.
Sign rule: if dot(n1,n2)<0 then n2=-n2.
Each face normal unit-normalized before summing; sum normalized.
Overlap area = intersection of two 2D projected triangles.
Rate = overlap/smaller projected area*100, rounded 2dp.
3D self-intersection unconfirmed. Outside-scope 8 separate. No fix.

# C1 grey 3D v111
OBJ identical to v110, no shape change. Face/vertex numbers 0-based.
Non-main faces: max(face vertex index) >= 11205, 15168 faces. Main 22406, total 37574.
Priority 409: zero=False AND coord_matches=0 from non-main non-shared hits 2343.
Run: python3 detail409.py (NumPy required)
Output hits409-detail.csv 815 detection records, 13 cols, boundary min_bary<1e-8: 7, normal 808.
Unconfirmed: whole 37574 audit, coplanar overlap, endpoint-only contact, shared-pair exhaustiveness, duplicate-coordinate intent.
Cross main-nonmain recorded.
Cross hits all 1031 CSV. Boundary/coplanar unconfirmed.
Summary AUDIT_SUMMARY.md. Run check_cross.py and detail409.py.
Independent check independent.csv.
Run in folder: python3 sweep_check.py; python3 detail409.py; python3 check_cross.py; python3 independent_check.py (NumPy)
Run python3 sat_check.py

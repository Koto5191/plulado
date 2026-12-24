# Audit summary v139
Main nonshared 9 (avatar/c1-grey-3d-v32-2026-12-24/c1-grey-3d-v32-regions.csv, v34 segments.csv), main shared1 interior 8 (v52 shared1-detail.txt), nonmain shared1 44=42+2+0 (v76 hits44-classified.csv), nonmain nonshared 2343=1007+927+409 (v81 nonmain-nonshared.log, v82 hits409.csv), cross 1031 candidates439802 (cross-hits.csv, AABB segment-triangle, not total intersections).
Zero-area 656, duplicate groups20 (v70 zero-area-causes.csv dup-coords.log, v71 dup-map.csv).
Unconfirmed: all37574 audit, shared-pair exhaustiveness, coplanar general, endpoint/boundary only, duplicate intent, formal adoption.
Run: python3 check_cross.py; python3 detail409.py (NumPy)
Independent attribute recheck 1440 rows, shared0 coord0. Sweep candidate extraction independent, intersection algorithm same.
Sweep independent cross candidates9433 hits1031 match.
Next: all 37574 faces audit plan, shared/coplanar/endpoint unconfirmed.
409: 404 interior, 5 boundary-only. Unconfirmed whole/shared/coplanar/endpoint/1007/927/duplicate intent.
Next priorities: 1007/927, shared, coplanar, endpoint.
 1032 cross-hits.csv
  410 hits409.csv
 1441 independent.csv
 2883 total

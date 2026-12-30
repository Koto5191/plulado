# C1 grey 3D v292 — audit records

## Scope and identity

- `c1-grey-3d-v292.obj` is byte-identical to the v152 OBJ. No vertex, face, or shape change was made for v292; this version adds v291 SHA256 recomputation audit; existing classes and the seven pairs are unchanged.
- Vertex and face numbers in the CSV files are 0-based.
- The OBJ contains 19,125 vertices and 37,574 faces.
- Main faces are the 22,406 faces whose maximum vertex index is below 11,205. The remaining 15,168 faces are treated as non-main faces in these checks.
- `AUDIT_SUMMARY.md` is the single summary of confirmed results, definitions, limitations, and unresolved items.
- `run.log` records the actual v292 execution described below. It is not carried over from v141 or v152.
- `SHA256SUMS.txt` contains SHA-256 values for the other 626 submitted files. The checksum file itself is excluded by design, so the submitted folder contains 627 files in total.

## Dependencies

- Python 3.
- NumPy for `detail409.py`, `check_cross.py`, `sweep_check.py`, `sat_check.py`, `independent_check.py`, and `aabb.py`.
- The recorded v243 run used Python 3.12.3 and NumPy 1.26.4.
- No network access is required.

## Formal reproduction procedure

Run the following commands once, in this order, from inside this folder. This is the only formal whole-folder reproduction procedure for v292.

1. `python3 detail1007.py`
   - Input: `pairs2343.csv`
   - Output: `detail1007-regenerated.csv`
2. `python3 detail927.py`
   - Input: `pairs2343.csv`
   - Output: `detail927-regenerated.csv`
3. `python3 detail409.py`
   - Inputs: `c1-grey-3d-v292.obj`, `hits409.csv`
   - Output: `hits409-detail.csv`
4. `python3 aggregate409.py`
   - Input: `hits409-detail.csv` produced by step 3
   - Output: `hits409-aggregate-regenerated.csv`
5. `python3 check_cross.py`
   - Input: `c1-grey-3d-v292.obj`
   - Output: `cross-hits.csv`
6. `python3 sweep_check.py`
   - Inputs: `c1-grey-3d-v292.obj`, `cross-hits.csv` produced by step 5
   - Outputs: `sweep-candidates.csv`, `sweep-hits.csv`
7. `python3 sat_check.py`
   - Inputs: `c1-grey-3d-v292.obj`, `sweep-candidates.csv` produced by step 6
   - Output: `sat-hits.csv`
8. `python3 independent_check.py`
   - Inputs: `c1-grey-3d-v292.obj`, `hits409.csv`, `cross-hits.csv`
   - Output: `independent.csv`
9. `python3 aabb.py`
   - Input: `c1-grey-3d-v292.obj`
   - Output: `aabb_candidates.csv`
10. `python3 shared_pairs.py`
    - Input: `c1-grey-3d-v292.obj`
    - Outputs: `shared_pairs.csv`, `shared_pairs.log`
11. `python3 shared_coordinate_audit.py`
    - Input: `c1-grey-3d-v292.obj`
    - Outputs: `coordinate-shared-pairs.csv`, `coordinate-only-pairs.csv`, `shared-coordinate-summary.csv`
12. `python3 shared_coordinate_audit_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `coordinate-shared-pairs.csv`, `coordinate-only-pairs.csv`
    - Output: independent mismatch counts on stdout; exit code 0 only on exact match
13. `python3 coordinate_only_classification.py`
    - Inputs: `c1-grey-3d-v292.obj`, `coordinate-only-pairs.csv`
    - Outputs: `coordinate-only-classification.csv`, `coordinate-only-classification-summary.csv`
14. `python3 coordinate_only_classification_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `coordinate-only-pairs.csv`, `coordinate-only-classification.csv`
    - Output: independent exact-clipping mismatch counts on stdout; exit code 0 only on exact match
15. `python3 all_mesh_candidates.py`
    - Input: `c1-grey-3d-v292.obj`
    - Outputs: `all-mesh-aabb-candidates.csv`, `all-mesh-candidate-summary.csv`
16. `python3 all_mesh_candidates_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `all-mesh-aabb-candidates.csv`, `aabb_candidates.csv`
    - Output: independent y-sweep mismatch counts on stdout; exit code 0 only on exact match
17. `python3 remaining_candidates_classification.py`
    - Inputs: `c1-grey-3d-v292.obj`, `all-mesh-aabb-candidates.csv`
    - Outputs: `remaining-candidates-classification.csv`, `remaining-candidates-classification-summary.csv`
    - Transport note: the submitted classification CSV is split into `remaining-candidates-classification.csv.part-00` and `remaining-candidates-classification.csv.part-01` because the single CSV exceeds the GitHub web upload limit. Concatenating the two parts in order reconstructs `remaining-candidates-classification.csv` byte for byte.
18. `python3 remaining_candidates_classification_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `all-mesh-aabb-candidates.csv`, `remaining-candidates-classification.csv`
    - Output: independent exact-clipping mismatch counts on stdout; exit code 0 only on exact match
19. `python3 segment_overlap_cause.py`
    - Inputs: `c1-grey-3d-v292.obj`, `remaining-candidates-classification.csv` or its two submitted parts
    - Outputs: `segment-overlap-cause.csv`, `segment-overlap-cause-summary.csv`
20. `python3 segment_overlap_cause_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `remaining-candidates-classification.csv` or its two submitted parts, `segment-overlap-cause.csv`
    - Output: independent mismatch counts on stdout; exit code 0 only on exact match
21. `python3 cluster_geometry.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`
    - Outputs: `cluster-geometry.csv`, `cluster-geometry-summary.csv`
22. `python3 cluster_geometry_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`, `cluster-geometry.csv`
    - Output: independent exact-clipping recomputation of intersection endpoints, bounding boxes, and arithmetic-mean centers; mismatch counts on stdout; exit code 0 only on exact match
23. `python3 segment_length_direction.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`
    - Outputs: `segment-length-direction.csv`, `segment-length-direction-summary.csv`
24. `python3 segment_length_direction_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`, `segment-length-direction.csv`, `segment-length-direction-summary.csv`
    - Outputs: `segment-length-direction-summary-independent.csv`; independent exact-clipping per-segment and 41-cluster summary mismatch counts on stdout; exit code 0 only on exact match
    - Definitions: direction is delta/length with sign canonicalized so the first component with absolute value above 1e-12 is positive; cluster direction is the normalized mean of canonical directions; coherence is mean absolute dot product to that direction; parallel means the exact Fraction cross product of the two deltas is (0, 0, 0). Summary statistics use unrounded lengths.

25. `python3 priority409_endpoint.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`
    - Outputs: `priority409-endpoint.csv`, `priority409-endpoint-summary.csv`
    - Definitions: endpoints are sorted lexicographically by exact coordinates; exact barycentric coordinates classify each endpoint on each triangle as face_interior (no zero), edge (one zero), or vertex (two zeros). No tolerance is used.
26. `python3 priority409_endpoint_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`, `priority409-endpoint.csv`, `priority409-endpoint-summary.csv`
    - Output: opposite-direction exact clipping with exact vertex/edge tests; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

27. `python3 priority409_endpoint_exact.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`
    - Outputs: `priority409-endpoint-exact.csv`, `priority409-endpoint-exact-summary.csv`
    - Definitions: exact values are stored as numerator/denominator; edge vertices are global 0-based OBJ vertex indices in cyclic face order; edge_t is the exact parameter from the first edge vertex to the second; vertex is the global 0-based index when applicable.
28. `python3 priority409_endpoint_exact_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `segment-overlap-cause.csv`, `priority409-endpoint-exact.csv`, `priority409-endpoint-exact-summary.csv`
    - Output: opposite-direction exact clipping, signed-area barycentric coordinates, and exact edge identification; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

29. `python3 priority409_connectivity.py`
    - Inputs: `priority409-endpoint-exact.csv`
    - Output: `priority409-connectivity.csv`
    - Definitions: segments are edges between exact rational endpoints; endpoints connect only when all three exact coordinates are equal. Rows cover each priority-409 cluster, all 409 segments, and each component pair.
30. `python3 priority409_connectivity_check.py`
    - Inputs: `priority409-endpoint-exact.csv`, `priority409-connectivity.csv`
    - Output: independent breadth-first-search connectivity recomputation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

31. `python3 priority409_traversal.py`
    - Inputs: `priority409-endpoint-exact.csv`
    - Outputs: `priority409-traversal.csv`, `priority409-traversal-summary.csv`
    - Definitions: cycles start at the lexicographically smallest exact endpoint and first take the smaller neighboring segment ID; the path starts at its lexicographically smaller degree-1 endpoint.
32. `python3 priority409_traversal_check.py`
    - Inputs: `priority409-endpoint-exact.csv`, `priority409-traversal.csv`, `priority409-traversal-summary.csv`
    - Output: independent coverage, continuity, identity, and closure validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

33. `python3 priority409_adjacency.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-endpoint-exact.csv`, `priority409-traversal.csv`
    - Outputs: `priority409-segment-face-correspondence.csv`, `priority409-traversal-adjacency.csv`, `priority409-traversal-adjacency-summary.csv`
    - Definitions: each traversal endpoint is matched to the exact endpoint record; consecutive segment pairs (including cycle closure) record shared faces, vertices, and edges.
34. `python3 priority409_adjacency_check.py`
    - Inputs: the same source records and the three v160 outputs
    - Output: independent correspondence and adjacency validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

35. `python3 priority409_shared_position.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-traversal-adjacency.csv`
    - Outputs: `priority409-shared-position.csv`, `priority409-shared-position-summary.csv`
    - Definitions: exact rational barycentric classification for shared faces, exact collinearity and parameter for shared edges, and exact equality for shared vertices.
36. `python3 priority409_shared_position_check.py`
    - Inputs: the same source records and the two v161 outputs
    - Output: independent signed-area barycentric validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

37. `python3 priority409_edge_distribution.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-shared-position.csv`
    - Outputs: `priority409-edge-distribution.csv`, `priority409-edge-distribution-summary.csv`
    - Definitions: exact rational edge parameters, squared distances from both endpoints, ordering, duplicates, and gaps on each shared edge.
38. `python3 priority409_edge_distribution_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-traversal-adjacency.csv`, and the two v162 outputs
    - Output: independent projection-based validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

39. `python3 priority409_point_edge.py`
    - Inputs: `priority409-shared-position.csv`, `priority409-edge-distribution.csv`
    - Outputs: `priority409-point-edge-correspondence.csv`, `priority409-multi-point-edges.csv`, `priority409-point-edge-summary.csv`
    - Definitions: each adjacency point is reverse-mapped to its hit edges and parameters; multi-point edges list the originating adjacency relation for each point.
40. `python3 priority409_point_edge_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-traversal-adjacency.csv`, and the three v163 outputs
    - Output: independent projection-based validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

41. `python3 priority409_edge_faces.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-point-edge-correspondence.csv`, `priority409-traversal-adjacency.csv`
    - Outputs: `priority409-edge-face-membership.csv`, `priority409-two-edge-points.csv`, `priority409-edge-face-summary.csv`
    - Definitions: every triangle face containing each hit edge is recorded; two-edge points are classified by whether the two edges share a triangle face.
42. `python3 priority409_edge_faces_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, correspondence and adjacency CSVs, and the three v164 outputs
    - Output: independent direct face-scan validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

43. `python3 priority409_face_connections.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-edge-face-membership.csv`, `priority409-two-edge-points.csv`
    - Outputs: `priority409-face-connections.csv`, `priority409-four-point-face-pairs.csv`, `priority409-repeated-faces.csv`, `priority409-face-connection-summary.csv`
    - Definitions: both faces on each hit edge are reconstructed; face pairs are classified as same face, shared edge, shared vertex, or disjoint; repeated faces are tracked.
44. `python3 priority409_face_connections_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, membership CSVs, and the four v165 outputs
    - Output: independent direct face-scan validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

45. `python3 priority409_face_occurrences.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-edge-face-membership.csv`
    - Outputs: `priority409-face-occurrences.csv`, `priority409-face-occurrence-summary.csv`, `priority409-face-occurrence-pairs.csv`, `priority409-face-occurrence-total.csv`
    - Definitions: every face occurrence is listed with adjacency point, edge, and component; occurrence pairs classify same edge, shared edge vertices, and same component.
46. `python3 priority409_face_occurrences_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, membership CSV, and the four v166 outputs
    - Output: independent direct face-scan validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

47. `python3 priority409_face_barycentric.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-face-occurrences.csv`, `priority409-shared-position.csv`
    - Outputs: `priority409-face-barycentric.csv`, `priority409-face-barycentric-pairs.csv`, `priority409-face-barycentric-summary.csv`
    - Definitions: exact rational point coordinates and barycentric coordinates are recorded; classification is face interior, edge, or vertex with no tolerance.
48. `python3 priority409_face_barycentric_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, occurrence and shared-position CSVs, and the three v167 outputs
    - Output: independent signed-area-vector validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

49. `python3 priority409_adjacent_face_edges.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-face-barycentric.csv`
    - Outputs: `priority409-adjacent-face-edges.csv`, `priority409-edge-record-groups.csv`, `priority409-face-edge-pairs.csv`, `priority409-adjacent-face-summary.csv`
    - Definitions: the adjacent face sharing each identified edge, directed edge order, and exact parameters from both faces are recorded.
50. `python3 priority409_adjacent_face_edges_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, barycentric CSV, and the four v168 outputs
    - Output: independent direct face-scan validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

51. `python3 priority409_pair_adjacent_relation.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority409-face-edge-pairs.csv`, `priority409-adjacent-face-edges.csv`
    - Outputs: `priority409-pair-adjacent-relation.csv`, `priority409-pair-adjacent-summary.csv`
    - Definitions: adjacent faces, shared vertices, and unified exact edge parameters are recorded for all 418 pairs.
52. `python3 priority409_pair_adjacent_relation_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face-edge pairs, barycentric CSV, and the two v169 outputs
    - Output: independent direct face-scan validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

53. `python3 priority409_face_graph.py`
    - Inputs: `priority409-pair-adjacent-relation.csv`
    - Outputs: `priority409-face-graph-connections.csv`, `priority409-face-graph-components.csv`, `priority409-face-graph-degrees.csv`, `priority409-face-graph-summary.csv`
    - Definitions: faces are graph vertices and each original-to-adjacent relation is a separate connection, preserving multiple points and edges.
54. `python3 priority409_face_graph_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the four v170 outputs
    - Output: independent breadth-first-search validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

55. `python3 priority409_simple_graph.py`
    - Inputs: `priority409-face-graph-connections.csv`
    - Outputs: `priority409-simple-graph-edges.csv`, `priority409-simple-graph-degrees.csv`, `priority409-simple-graph-components.csv`, `priority409-simple-graph-trace.csv`, `priority409-simple-graph-summary.csv`
    - Definitions: each unordered face pair is one simple edge; all corresponding multigraph connections remain linked.
56. `python3 priority409_simple_graph_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the five v171 outputs
    - Output: independent union-find validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

57. `python3 priority409_graph_structure.py`
    - Inputs: `priority409-simple-graph-edges.csv`
    - Outputs: `priority409-graph-structure-components.csv`, `priority409-graph-bridges.csv`, `priority409-graph-articulations.csv`, `priority409-graph-biconnected.csv`, `priority409-graph-edge-classification.csv`, `priority409-graph-structure-summary.csv`
    - Definitions: cycle rank is edges - faces + 1 per component; connection counts remain attached to every classified edge.
58. `python3 priority409_graph_structure_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the six v172 outputs
    - Output: independent removal-test and iterative-DFS validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

59. `python3 priority409_block_cut.py`
    - Inputs: biconnected, articulation, bridge, and edge-classification CSVs
    - Outputs: `priority409-block-cut-articulations.csv`, `priority409-block-cut-blocks.csv`, `priority409-block-cut-connections.csv`, `priority409-bridge-contracted-components.csv`, `priority409-bridge-contracted-edges.csv`, `priority409-block-cut-summary.csv`
    - Definitions: block-cut connections join each biconnected block to its articulation faces; contracted components remove all bridges.
60. `python3 priority409_block_cut_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the six v174 outputs
    - Output: independent removal-test and iterative-DFS validation; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
61. `python3 priority409_contracted_graph.py`
    - Inputs: bridge-contracted component and edge CSVs from step 59
    - Outputs: `priority409-contracted-graph-nodes.csv`, `priority409-contracted-graph-components.csv`, `priority409-contracted-graph-bridges.csv`, `priority409-contracted-graph-summary.csv`
    - Definitions: contracted nodes keep v174 contracted_index; bridges are contracted graph edges; diameter is the longest shortest path in edges.
62. `python3 priority409_contracted_graph_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, bridge-contracted edge CSV, and the four v175 outputs
    - Output: independent reconstruction from the pair relation and OBJ, with bridges re-determined by DFS lowlink; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
63. `python3 priority409_block_cut_graph.py`
    - Inputs: block-cut block, articulation, and connection CSVs, biconnected CSV, and contracted-graph bridge CSV
    - Outputs: `priority409-block-cut-graph-nodes.csv`, `priority409-block-cut-graph-components.csv`, `priority409-block-cut-bridge-blocks.csv`, `priority409-block-cut-crosscheck.csv`, `priority409-block-cut-graph-summary.csv`
    - Definitions: block nodes are B1-B18 and articulation nodes are A<face>; diameter is the longest shortest path in edges.
64. `python3 priority409_block_cut_graph_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, contracted-graph bridge CSV, and the five v176 outputs
    - Output: independent reconstruction of biconnected components by DFS edge stack and articulations by lowlink; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
65. `python3 priority409_block_internal.py`
    - Inputs: biconnected, articulation, connection, and bridge-block CSVs
    - Outputs: `priority409-block-internal.csv`, `priority409-block-vertex-deletion.csv`, `priority409-block-maximality.csv`, `priority409-block-internal-summary.csv`
    - Definitions: bridge blocks (2 vertices, 1 edge) are recorded separately from biconnected blocks in vertex-deletion tests.
66. `python3 priority409_block_internal_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the four v177 outputs
    - Output: independent reconstruction with union-find connectivity checks; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
67. `python3 priority409_block_membership.py`
    - Inputs: biconnected and articulation CSVs
    - Outputs: `priority409-block-vertex-membership.csv`, `priority409-block-pair-sharing.csv`, `priority409-block-edge-membership.csv`, `priority409-block-membership-summary.csv`
68. `python3 priority409_block_membership_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the four v178 outputs
    - Output: independent reconstruction of blocks and articulations; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
69. `python3 priority409_obj_face_mapping.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, block membership CSVs
    - Outputs: `priority409-obj-vertex-mapping.csv`, `priority409-obj-edge-mapping.csv`, `priority409-obj-mapping-summary.csv`
70. `python3 priority409_obj_face_mapping_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, pair relation CSV, and the three v179 outputs
    - Output: independent OBJ face parsing and mapping comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
71. `python3 priority409_obj_face_records.py`
    - Inputs: `c1-grey-3d-v292.obj`, vertex mapping CSV, edge mapping CSV
    - Outputs: `priority409-obj-face-records.csv`, `priority409-obj-face-records-summary.csv`
72. `python3 priority409_obj_face_records_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, vertex mapping CSV, edge mapping CSV, and the two v180 outputs
    - Output: independent OBJ face-record parsing and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
73. `python3 priority409_vertex_records.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV
    - Outputs: `priority409-vertex-record-mapping.csv`, `priority409-vertex-record-summary.csv`
74. `python3 priority409_vertex_records_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two v181 outputs
    - Output: independent vertex-record reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
75. `python3 priority409_vertex_frequency.py`
    - Inputs: vertex-record mapping CSV
    - Outputs: `priority409-vertex-frequency.csv`, `priority409-vertex-duplicate-coords.csv`, `priority409-vertex-frequency-summary.csv`
76. `python3 priority409_vertex_frequency_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the three v182 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
77. `python3 priority409_local_structure.py`
    - Inputs: face records CSV
    - Outputs: `priority409-local-edges.csv`, `priority409-local-structure.csv`, `priority409-local-structure-summary.csv`
78. `python3 priority409_local_structure_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the three v183 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
79. `python3 priority409_local_shape.py`
    - Inputs: face records CSV
    - Outputs: `priority409-local-shape.csv`, `priority409-local-shape-summary.csv`
80. `python3 priority409_local_shape_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two v184 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
81. `python3 priority409_local_path.py`
    - Inputs: face records CSV
    - Outputs: `priority409-local-path.csv`, `priority409-local-path-summary.csv`
82. `python3 priority409_local_path_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two v185 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
83. `python3 priority409_face_transitions.py`
    - Inputs: face records CSV, local path CSV
    - Outputs: `priority409-face-transitions.csv`, `priority409-face-transitions-summary.csv`
84. `python3 priority409_face_transitions_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, local path CSV, and the two v186 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
85. `python3 priority409_shared_edge_occurrences.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, face transitions CSV
    - Outputs: `priority409-shared-edge-occurrences.csv`, `priority409-shared-edge-occurrences-summary.csv`
86. `python3 priority409_shared_edge_occurrences_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, face transitions CSV, and the two v187 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
87. `python3 priority409_orientation_consistency.py`
    - Inputs: face records CSV, shared edge occurrences CSV
    - Outputs: `priority409-orientation-faces.csv`, `priority409-orientation-components.csv`, `priority409-orientation-summary.csv`
88. `python3 priority409_orientation_consistency_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, face transitions CSV, and the three v188 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
89. `python3 priority409_boundary_edges.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, orientation faces CSV
    - Outputs: `priority409-boundary-edges.csv`, `priority409-boundary-edges-summary.csv`
90. `python3 priority409_boundary_edges_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, orientation faces CSV, and the two v189 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
91. `python3 priority409_boundary_components.py`
    - Inputs: boundary edges CSV
    - Outputs: `priority409-boundary-components.csv`, `priority409-boundary-edge-components.csv`, `priority409-boundary-components-summary.csv`
92. `python3 priority409_boundary_components_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, and the three v190 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
93. `python3 priority409_boundary_direction.py`
    - Inputs: boundary edges CSV and boundary edge components CSV
    - Outputs: `priority409-boundary-direction-vertices.csv`, `priority409-boundary-direction-order.csv`, `priority409-boundary-direction-components.csv`, `priority409-boundary-direction-summary.csv`
94. `python3 priority409_boundary_direction_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, orientation faces CSV, boundary edge components CSV, and the four v191 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
95. `python3 priority409_boundary_face_components.py`
    - Inputs: boundary edges CSV, boundary edge components CSV, orientation faces CSV
    - Outputs: `priority409-boundary-face-component-edges.csv`, `priority409-boundary-component-face-breakdown.csv`, `priority409-face-component-boundary-breakdown.csv`, `priority409-boundary-face-components-summary.csv`
96. `python3 priority409_boundary_face_components_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, boundary edge components CSV, orientation faces CSV, and the four v192 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
97. `python3 priority409_face_component_boundary_direction.py`
    - Inputs: boundary face component edges CSV, boundary direction order CSV, boundary direction vertices CSV, boundary direction components CSV
    - Outputs: `priority409-face-component-boundary-direction-edges.csv`, `priority409-face-component-boundary-direction-vertices.csv`, `priority409-face-component-boundary-direction-components.csv`, `priority409-face-component-boundary-direction-summary.csv`
98. `python3 priority409_face_component_boundary_direction_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, boundary edge components CSV, orientation faces CSV, boundary edges CSV, and the four v193 outputs
    - Output: independent OBJ reconstruction and comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
99. `python3 priority409_directed_cycle_face_components.py`
    - Inputs: boundary direction order CSV, boundary face component edges CSV, face component boundary direction components CSV
    - Outputs: `priority409-directed-cycle-edges.csv`, `priority409-directed-cycle-vertices.csv`, `priority409-directed-cycles.csv`, `priority409-directed-cycle-summary.csv`
100. `python3 priority409_directed_cycle_face_components_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, boundary edge components CSV, orientation faces CSV, boundary edges CSV, boundary direction order CSV, and the four v194 outputs
    - Output: independent OBJ reconstruction and successor-cycle comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
101. `python3 priority409_cycle_face_membership.py`
    - Inputs: directed cycle edges CSV
    - Outputs: `priority409-cycle-face-edges.csv`, `priority409-cycle-face-membership.csv`, `priority409-checked-face-cycle-membership.csv`, `priority409-face-component-cycle-faces.csv`, `priority409-cycle-face-summary.csv`
102. `python3 priority409_cycle_face_membership_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, shared edge occurrences CSV, boundary edge components CSV, orientation faces CSV, boundary edges CSV, directed cycle edges CSV, and the five v195 outputs
    - Output: independent OBJ reconstruction and cross-tabulation comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
103. `python3 priority409_face_edge_composition.py`
    - Inputs: face records CSV, shared edge occurrences CSV, boundary edges CSV
    - Outputs: `priority409-face-edge-composition-edges.csv`, `priority409-face-edge-composition-faces.csv`, `priority409-face-edge-composition-summary.csv`
104. `python3 priority409_face_edge_composition_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the three v196 outputs
    - Output: independent OBJ reconstruction classified by checked-face occurrence count; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
105. `python3 priority409_vertex_edge_degrees.py`
    - Inputs: boundary edges CSV, shared edge occurrences CSV, face edge composition edges CSV
    - Outputs: `priority409-vertex-edge-degree-edges.csv`, `priority409-vertex-edge-degrees.csv`, `priority409-vertex-edge-degree-summary.csv`
106. `python3 priority409_vertex_edge_degrees_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the three v197 outputs
    - Output: independent OBJ reconstruction and endpoint-counter comparison; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
107. `python3 priority409_vertex_cycle_component.py`
    - Inputs: vertex edge degrees CSV, directed cycle vertices CSV, orientation faces CSV, face records CSV
    - Outputs: `priority409-vertex-cycle-component.csv`, `priority409-vertex-cycle-summary.csv`, `priority409-vertex-component-cross.csv`, `priority409-vertex-cycle-component-summary.csv`
108. `python3 priority409_vertex_cycle_component_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the four v198 outputs
    - Output: independent OBJ reconstruction with union-find boundary cycles and breadth-first face components; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
109. `python3 priority409_component_membership.py`
    - Inputs: orientation faces CSV, face records CSV, boundary edges CSV, shared edge occurrences CSV, vertex cycle component CSV
    - Outputs: `priority409-component-faces.csv`, `priority409-component-vertices.csv`, `priority409-component-edges.csv`, `priority409-component-membership.csv`, `priority409-component-membership-summary.csv`
110. `python3 priority409_component_membership_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the five v199 outputs
    - Output: independent OBJ reconstruction with breadth-first face components and union-find boundary cycles; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
111. `python3 priority409_component_euler.py`
    - Inputs: component faces CSV, component vertices CSV, component edges CSV, component membership CSV
    - Outputs: `priority409-component-euler.csv`, `priority409-component-euler-summary.csv`
112. `python3 priority409_component_euler_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, component membership CSVs, and the two v200 outputs
    - Output: independent OBJ reconstruction with breadth-first face components and union-find boundary cycles; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
113. `python3 priority409_vertex_link.py`
    - Inputs: face records CSV
    - Outputs: `priority409-vertex-link.csv`, `priority409-vertex-link-summary.csv`
114. `python3 priority409_vertex_link_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two v201 outputs
    - Output: independent OBJ reconstruction with union-find link components; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

115. `python3 priority409_vertex_link_order.py`
    - Inputs: vertex link CSV
    - Outputs: `priority409-vertex-link-order.csv`, `priority409-vertex-link-order-summary.csv`
116. `python3 priority409_vertex_link_order_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two v202 outputs
    - Output: independent OBJ reconstruction with stack successor walk; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

117. `python3 priority409_vertex_link_faces.py`
    - Inputs: face records CSV, vertex link order CSV
    - Outputs: `priority409-vertex-link-faces.csv`, `priority409-vertex-link-faces-summary.csv`
118. `python3 priority409_vertex_link_faces_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two v203 outputs
    - Output: independent OBJ reconstruction of link-edge to face correspondence; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

119. `python3 priority409_vertex_link_mesh_edges.py`
    - Inputs: face records CSV, vertex link faces CSV
    - Outputs: `priority409-vertex-link-mesh-edges.csv`, `priority409-vertex-link-mesh-edges-summary.csv`
120. `python3 priority409_vertex_link_mesh_edges_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two link relation outputs
    - Output: independent OBJ reconstruction of link-vertex to mesh-edge correspondence; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

`shared_pairs.log` is a generated side output and is not one of the 627 submitted files. The other outputs named above are included in the submission.

After reproduction, verify file integrity from inside this folder with:

```sh
sha256sum -c SHA256SUMS.txt
```

That command checks the 626 files listed in `SHA256SUMS.txt`. It does not check `SHA256SUMS.txt` itself.

## Individual checks

Running one script by itself is an individual check, not the formal whole-folder reproduction procedure. In particular:

- `aggregate409.py` depends on the current `hits409-detail.csv`.
- `sweep_check.py` compares against the current `cross-hits.csv`.
- `sat_check.py` depends on the current `sweep-candidates.csv`.
- `independent_check.py` depends on the current `hits409.csv` and `cross-hits.csv`.

For a whole-folder result, use the one-hundred-sixty-eight-step formal procedure in this README rather than combining separate partial runs.

121. `python3 priority409_mesh_edge_reciprocity.py`
    - Inputs: vertex link mesh edges CSV, boundary edges CSV, shared edge occurrences CSV
    - Outputs: `priority409-mesh-edge-reciprocity.csv`, `priority409-mesh-edge-reciprocity-summary.csv`
122. `python3 priority409_mesh_edge_reciprocity_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two link relation outputs
    - Output: independent OBJ reconstruction of mesh-edge reciprocity; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

123. `python3 priority409_edge_degree_reconstruction.py`
    - Inputs: mesh edge reciprocity CSV, vertex edge degrees CSV
    - Outputs: `priority409-edge-degree-reconstruction.csv`, `priority409-edge-degree-reconstruction-summary.csv`
124. `python3 priority409_edge_degree_reconstruction_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two link relation outputs
    - Output: independent OBJ reconstruction of vertex degrees; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

125. `python3 priority409_degree_link_correspondence.py`
    - Inputs: edge degree reconstruction CSV, vertex link CSV
    - Outputs: `priority409-degree-link-correspondence.csv`, `priority409-degree-link-correspondence-summary.csv`
126. `python3 priority409_degree_link_correspondence_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the degree-link correspondence outputs
    - Output: independent OBJ reconstruction of degrees and links; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
127. `python3 priority409_link_edge_relation.py`
    - Inputs: degree-link correspondence CSV
    - Outputs: `priority409-link-edge-relation.csv`, `priority409-link-edge-relation-summary.csv`
128. `python3 priority409_link_edge_relation_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the link-edge relation outputs
    - Output: independent OBJ reconstruction of link vertices, link edges, shared degree, and boundary degree; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
129. `python3 priority409_link_vertex_edge_relation.py`
    - Inputs: link-edge relation CSV
    - Outputs: `priority409-link-vertex-edge-relation.csv`, `priority409-link-vertex-edge-relation-summary.csv`
130. `python3 priority409_link_vertex_edge_relation_check.py`
131. `python3 priority410_link_graph.py`
132. `python3 priority410_link_graph_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, face records CSV, and the two link relation outputs
    - Output: independent OBJ reconstruction of link vertices and link edges; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

133. `python3 priority411_face_component_link.py`
    - Inputs: face-graph components CSV, checked face records CSV, link graph CSV, link graph classification CSV
    - Outputs: `priority411-vertex-face-component.csv`, `priority411-face-component-link.csv`, `priority411-face-component-link-summary.csv`
134. `python3 priority411_face_component_link_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, checked face records CSV, and the three priority411 outputs
    - Output: independent OBJ reconstruction of face-graph components (faces connected by a shared edge) and vertex link graphs, re-aggregated per component; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match

135. `python3 priority412_component_link_degree.py`
    - Inputs: vertex face-component assignment CSV, face-component link CSV, link graph CSV, link graph degree CSV, link graph classification CSV
    - Outputs: `priority412-vertex-link-degree.csv`, `priority412-component-link-degree.csv`, `priority412-component-link-degree-summary.csv`
136. `python3 priority412_component_link_degree_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, checked face records CSV, face-graph components CSV (face-ID sets for component correspondence), and the three priority412 outputs
    - Output: independent OBJ reconstruction of face-graph components and vertex link graphs with degree distributions re-aggregated per component; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
137. `python3 priority413_exact_intersection.py`
    - Inputs: `c1-grey-3d-v292.obj`
    - Outputs: `priority413-candidates.csv`, `priority413-intersection.csv`, `priority413-blocks.csv`, `priority413-summary.csv`; all 339,854,208 main/non-main pairs processed in blocks, integer AABB candidates, exact integer/rational relation classification with degenerate involvement as a separate attribute
138. `python3 priority413_exact_intersection_check.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority413-candidates.csv`, `priority413-intersection.csv`
    - Outputs: `priority413-checker-intersection.csv`; independent exact rational interval classification and exact integer sweep candidate reconstruction; missing/extra/mismatch/duplicate counts on stdout; exit code 0 only on exact match
139. `python3 priority413_old_compare.py`
    - Inputs: `priority413-intersection.csv`, `priority413-candidates.csv`, `cross-hits.csv`, `sweep-hits.csv`, `sat-hits.csv`, `sweep-candidates.csv`
    - Output: `priority413-old-comparison.csv`; pair-set comparison against the older Cross/Sweep/SAT outputs
140. `python3 priority414_classifier_tests.py`
    - Inputs: synthetic test coordinates fixed in the script; the priority413 main and checker classifier functions
    - Output: `priority414-classifier-tests.csv`; expected, main and checker relation and degenerate-involved values per case; exit code 0 only when all cases match
141. `python3 priority415_invariance_tests.py`
    - Inputs: the priority414 synthetic cases and expected values; vertex-order (36 per case), input-swap (2), translation (3) and axis transforms (48)
    - Output: `priority415-invariance-tests.csv`; 1,602 rows keyed by case_id and transform_id; exit code 0 only when expected, main and checker values match for all rows
142. `python3 priority416_import_evidence.py`
    - Inputs: `priority414-classifier-tests.csv` from step 140; imports CASES and runs the step 141 command alone
    - Output: `priority416-import-evidence.txt`; raw before/after SHA256 and modification-time evidence with UTC timestamps, commands and exit code; exit code 0 only when hash and mtime are unchanged
143. `python3 priority417_within_region_intersection.py`
    - Inputs: `c1-grey-3d-v292.obj`; unchanged priority413 main classifier
    - Outputs: `priority417-within-region-intersection.csv`, `priority417-within-region-blocks.csv`, `priority417-within-region-summary.csv`; all 251,003,215 main/main and 115,026,528 non-main/non-main pairs processed in blocks, integer AABB candidates, exact relation classification, degenerate involvement as a separate attribute, and mutually exclusive shared-index / coordinate-only / no-shared categories with total pair counts per category
144. `python3 priority417_within_region_check.py`
    - Inputs: `priority417-within-region-intersection.csv`, `all-mesh-aabb-candidates.csv`, remaining and coordinate-only classification files; unchanged priority413 checker classifier
    - Outputs: `priority417-within-region-checker.csv`, `priority417-checker-mismatches.csv`, `priority417-old-comparison.csv`; independent x-sweep candidate reconstruction and checker classification, main/checker mismatch pairs recorded without changing either classifier, and pair-set comparison against the older all-mesh candidate and classified sets; exit code 0 only when candidate sets match and there are no duplicates

145. `python3 priority418_seven_pairs.py`
    - Inputs: `c1-grey-3d-v292.obj`; the seven disagreement pairs from v223; unchanged priority413 main and checker classifiers
    - Outputs: `priority418-seven-pairs-geometry.csv`, `priority418-seven-pairs-main-intermediate.csv`, `priority418-seven-pairs-checker-intermediate.csv`, `priority418-seven-pairs-comparison.csv`; exact rational plane, intersection-line, overlap-segment endpoint and midpoint reconstruction with barycentric coordinates, signs and interior/edge/vertex positions for both triangles, plus both classifiers' intermediate judgments; no reclassification

146. `python3 priority419_third_path.py`
    - Inputs: `c1-grey-3d-v292.obj`; the seven disagreement pairs; one synthetic case; unchanged priority413 main and checker classifiers for path comparison only
    - Outputs: `priority419-third-path.csv`, `priority419-classifier-paths.csv`, `priority419-synthetic-case.csv`; third computation path built without reusing either classifier's functions: own OBJ parsing, own triangle-plane segment construction, common-part dimension, squared length, barycentric coordinates and positions

147. `python3 priority420_classification_tables.py`
    - Inputs: `priority419-third-path.csv`, `priority419-classifier-paths.csv`, `CLASSIFICATION_SPEC.md`
    - Outputs: `priority420-position-table.csv`, `priority420-classifier-correspondence.csv`, `priority420-seven-pairs-mapping.csv`

148. `python3 priority421_spec_check.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: none (asserts specification terms and seven-pair mapping unchanged)

149. `python3 priority422_spec_check.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: none (asserts degenerate dimension-1 classes and seven-pair mapping unchanged)

150. `python3 priority423_spec_check.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: none (asserts endpoint attribute system and seven-pair mapping unchanged)

151. `python3 priority424_spec_check.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: none (asserts endpoint ordering rule and seven-pair mapping unchanged)

152. `python3 priority425_spec_check.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: none (asserts endpoint ordering cases and seven-pair mapping unchanged)

153. `python3 priority426_coverage_audit.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority426-coverage-cases.csv`

154. `python3 priority427_coverage_coordinates.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority427-coverage-coordinates.csv`

155. `python3 priority428_endpoint_combinations.py`
    - Inputs: `CLASSIFICATION_SPEC.md`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority428-endpoint-combinations.csv`, `priority428-dimension0-combinations.csv`

156. `python3 priority429_dimension0_fix.py`
    - Inputs: `priority427-coverage-coordinates.csv`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority429-dimension0-combinations.csv`

157. `python3 priority430_dimension0_examples.py`
    - Inputs: `priority429-dimension0-combinations.csv`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority430-dimension0-combinations.csv`

158. `python3 priority431_dimension0_recheck.py`
    - Inputs: `priority430-dimension0-combinations.csv`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority431-dimension0-recheck.csv`

159. `python3 priority432_cross_consistency.py`
    - Inputs: `priority430-dimension0-combinations.csv`, `priority431-dimension0-recheck.csv`, `priority428-endpoint-combinations.csv`, `priority427-coverage-coordinates.csv`, `priority420-seven-pairs-mapping.csv`, `CLASSIFICATION_SPEC.md`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority432-cross-consistency.csv`

160. `python3 priority433_checker_scope.py`
    - Inputs: `priority432_cross_consistency.py`, `priority430-dimension0-combinations.csv`, `priority431-dimension0-recheck.csv`, `priority428-endpoint-combinations.csv`, `priority427-coverage-coordinates.csv`, `priority420-seven-pairs-mapping.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority433-checker-scope.csv`

161. `python3 priority434_seven_pairs.py`
    - Inputs: `priority420-seven-pairs-mapping.csv`, `priority419-third-path.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority434-seven-pairs-correspondence.csv`

162. `python3 priority435_decision_paths.py`
    - Inputs: `priority418-seven-pairs-main-intermediate.csv`, `priority418-seven-pairs-checker-intermediate.csv`, `priority418-seven-pairs-comparison.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority435-decision-paths.csv`

163. `python3 priority436_decision_recheck.py`
    - Inputs: `priority435-decision-paths.csv`, `SPEC_CHANGES_v242.md`
    - Outputs: `priority436-decision-recheck.csv`

164. `python3 priority437_bary_rederive.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority418-seven-pairs-geometry.csv`, `priority435-decision-paths.csv`, `SPEC_CHANGES_v243.md`
    - Outputs: `priority437-bary-rederive.csv`

165. `python3 priority438_endpoint_rederive.py`
    - Inputs: `c1-grey-3d-v292.obj`, `priority418-seven-pairs-geometry.csv`, `priority437-bary-rederive.csv`, `SPEC_CHANGES_v244.md`
    - Outputs: `priority438-endpoint-rederive.csv`

166. `python3 priority439_key_match.py`
    - Inputs: `priority418-seven-pairs-geometry.csv`, `priority437-bary-rederive.csv`, `priority438-endpoint-rederive.csv`, `SPEC_CHANGES_v245.md`
    - Outputs: `priority439-key-match.csv`

167. `python3 priority440_numeric_key_compare.py`
    - Inputs: `priority418-seven-pairs-geometry.csv`, `priority437-bary-rederive.csv`, `priority438-endpoint-rederive.csv`, `SPEC_CHANGES_v246.md`
    - Outputs: `priority440-numeric-key-compare.csv`

168. `python3 priority441_bary_match_check.py`
    - Inputs: `priority418-seven-pairs-geometry.csv`, `priority437-bary-rederive.csv`, `priority438-endpoint-rederive.csv`, `SPEC_CHANGES_v247.md`
    - Outputs: `priority441-bary-match-check.csv`

169. `python3 priority442_scope_check.py`
170. `python3 priority443_dimension1_recheck.py` - independently recomputes the 21 realizable dimension-1 endpoint combinations from coordinates, checks A/B swap and existing evidence, and reviews the 4 impossible combinations. Inputs: `priority428-endpoint-combinations.csv`. Outputs: `priority443-dimension1-recheck.csv`, `priority443-dimension1-impossible-review.csv`, `priority443-dimension1-summary.csv`.
171. `python3 priority444_cross_table_check.py` - row-level cross-table consistency for dimension 0 (36), dimension 1 (25), v233 cases (26), and the seven pairs. Inputs: `priority432-cross-consistency.csv`, `priority430-dimension0-combinations.csv`, `priority431-dimension0-recheck.csv`, `priority428-endpoint-combinations.csv`, `priority427-coverage-coordinates.csv`, `priority420-seven-pairs-mapping.csv`. Output: `priority444-cross-table-check.csv`.
172. `python3 priority445_cross_table_complete.py` - dimension 1 recheck/impossible correspondence to the 25 table and individual cross-consistency results. Inputs: `priority428-endpoint-combinations.csv`, `priority443-dimension1-recheck.csv`, `priority443-dimension1-impossible-review.csv`, `priority432-cross-consistency.csv`. Output: `priority445-cross-table-complete.csv`.
173. `python3 priority446_record_strength.py` - explicit row/key uniqueness, direct ordered evidence comparison, impossible correspondence, cross-consistency record/source separation. Output: `priority446-record-strength.csv`.
174. `python3 priority447_a06_seven_pairs.py` - A06 seven-pair ordered face ID, dimension, position, length, endpoint attribute and label record correspondence. Output: `priority447-a06-seven-pairs.csv`.
175. `python3 priority448_a06_endpoint_compare.py` - A06 endpoint attributes 28 items direct comparison across comparison/geometry/v240/v226 records. Output: `priority448-a06-endpoint-compare.csv`.
176. `python3 priority449_a06_individual.py` - A06 individual confirmation of seven pairs. Output: `priority449-a06-individual.csv`, `A06_INDIVIDUAL_v256.md`.
177. `python3 priority450_a06_evidence.py` - A06 individual evidence with per-pair values. Output: `priority450-a06-evidence.csv`, `A06_EVIDENCE_v257.md`.
    - Inputs: `priority418-seven-pairs-geometry.csv`, `priority418-seven-pairs-comparison.csv`, `priority434-seven-pairs-correspondence.csv`, `priority420-seven-pairs-mapping.csv`, `priority435-decision-paths.csv`
    - Outputs: `priority450-a06-evidence.csv`, `A06_EVIDENCE_v257.md`
178. `python3 priority451_a04_status.py` - A04 status record. Output: `priority451-a04-status.csv`, `A04_STATUS_v258.md`.
179. `python3 priority452_a04_source.py` - A04 source record. Output: `priority452-a04-source.csv`, `A04_SOURCE_v259.md`.
180. `python3 priority453_a04_state.py` - A04 state consistency. Output: `priority453-a04-state.csv`, `A04_STATE_v260.md`.
181. `python3 priority454_a04_compare.py` - A04 record comparison. Output: `priority454-a04-compare.csv`, `A04_COMPARE_v261.md`.
182. `python3 priority455_a04_realcompare.py` - A04 real comparison. Output: `priority455-a04-realcompare.csv`, `A04_REALCOMPARE_v262.md`.
183. `python3 priority456_a04_mutation.py` - A04 mutation test. Output: `priority456-a04-mutation.csv`, `A04_MUTATION_v263.md`.
184. `python3 priority457_a04_extract.py` - A04 extract test. Output: `priority457-a04-extract.csv`, `A04_EXTRACT_v264.md`.
185. `python3 priority458_a04_falsepositive.py` - A04 extractor false-detection test. Output: `priority458-a04-falsepositive.csv`, `A04_FALSEPOSITIVE_v265.md`.
186. `python3 priority459_a04_uncertainty.py` - A04 extractor uncertainty inventory. Output: `priority459-a04-uncertainty.csv`, `A04_UNCERTAINTY_v266.md`.
187. `python3 priority460_version_consistency.py` - Version/reference consistency audit across v258-v266 records. Output: `priority460-version-consistency.csv`, `VERSION_CONSISTENCY_v267.md`.
188. `python3 priority461_runlog_compare.py` - README/run.log command sequence comparison for v258-v266. Output: `priority461-runlog-compare.csv`, `RUNLOG_COMPARE_v268.md`.
189. `python3 priority462_audit_summary_consistency.py` - AUDIT_SUMMARY description consistency audit for v258-v268. Output: `priority462-audit-summary-consistency.csv`, `AUDIT_SUMMARY_CONSISTENCY_v269.md`.
190. `python3 priority463_entity_reference.py` - Entity-reference consistency audit for v258-v269. Output: `priority463-entity-reference.csv`, `ENTITY_REFERENCE_v270.md`.
191. `python3 priority464_sha_value.py` - SHA256 value recomputation audit for v258-v270. Output: `priority464-sha-value.csv`, `SHA_VALUE_v271.md`.
192. `python3 priority465_manifest_csv_correspondence.py` - Manifest/CSV correspondence audit for v258-v270. Output: `priority465-manifest-csv-correspondence.csv`, `MANIFEST_CSV_CORRESPONDENCE_v272.md`.
193. `python3 priority466_anomaly_detection.py` - priority465 anomaly-detection test in isolated temp data. Output: `priority466-anomaly-detection.csv`, `ANOMALY_DETECTION_v273.md`.
194. `python3 priority467_input_format.py` - priority465 input-format behaviour test in isolated temp data. Output: `priority467-input-format.csv`, `INPUT_FORMAT_v274.md`.
195. `python3 priority468_untested_inputs.py` - priority465 untested-input audit in isolated temp data. Output: `priority468-untested-inputs.csv`, `UNTESTED_INPUTS_v275.md`.
196. `python3 priority469_source_path.py` - priority465 source-path audit and synthetic cases. Output: `priority469-source-path.csv`, `SOURCE_PATH_v276.md`.
197. `python3 priority470_v276_sha_recompute.py` - v276 SHA256 recomputation audit. Output: `priority470-v276-sha-recompute.csv`, `V276_SHA_RECOMPUTE_v277.md`.
198. `python3 priority471_v277_sha_recompute.py` - v277 SHA256 recomputation audit. Output: `priority471-v277-sha-recompute.csv`, `V277_SHA_RECOMPUTE_v278.md`.
199. `python3 priority472_v278_sha_recompute.py` - v278 SHA256 recomputation audit. Output: `priority472-v278-sha-recompute.csv`, `V278_SHA_RECOMPUTE_v279.md`.
200. `python3 priority473_v279_sha_recompute.py` - v279 SHA256 recomputation audit. Output: `priority473-v279-sha-recompute.csv`, `V279_SHA_RECOMPUTE_v280.md`.
201. `python3 priority474_v280_sha_recompute.py` - v280 SHA256 recomputation audit. Output: `priority474-v280-sha-recompute.csv`, `V280_SHA_RECOMPUTE_v281.md`.
202. `python3 priority475_v281_sha_recompute.py` - v281 SHA256 recomputation audit. Output: `priority475-v281-sha-recompute.csv`, `V281_SHA_RECOMPUTE_v282.md`.
203. `python3 priority476_v282_sha_recompute.py` - v282 SHA256 recomputation audit. Output: `priority476-v282-sha-recompute.csv`, `V282_SHA_RECOMPUTE_v283.md`.
204. `python3 priority477_v283_sha_recompute.py` - v283 SHA256 recomputation audit. Output: `priority477-v283-sha-recompute.csv`, `V283_SHA_RECOMPUTE_v284.md`.
205. `python3 priority478_v284_sha_recompute.py` - v284 SHA256 recomputation audit. Output: `priority478-v284-sha-recompute.csv`, `V284_SHA_RECOMPUTE_v285.md`.
206. `python3 priority479_v285_sha_recompute.py` - v285 SHA256 recomputation audit. Output: `priority479-v285-sha-recompute.csv`, `V285_SHA_RECOMPUTE_v286.md`.
207. `python3 priority480_v286_sha_recompute.py` - v286 SHA256 recomputation audit. Output: `priority480-v286-sha-recompute.csv`, `V286_SHA_RECOMPUTE_v287.md`.
208. `python3 priority481_v287_sha_recompute.py` - v287 SHA256 recomputation audit. Output: `priority481-v287-sha-recompute.csv`, `V287_SHA_RECOMPUTE_v288.md`.
209. `python3 priority482_v288_sha_recompute.py` - v288 SHA256 recomputation audit. Output: `priority482-v288-sha-recompute.csv`, `V288_SHA_RECOMPUTE_v289.md`.
210. `python3 priority483_v289_sha_recompute.py` - v289 SHA256 recomputation audit. Output: `priority483-v289-sha-recompute.csv`, `V289_SHA_RECOMPUTE_v290.md`.
211. `python3 priority484_v290_sha_recompute.py` - v290 SHA256 recomputation audit. Output: `priority484-v290-sha-recompute.csv`, `V290_SHA_RECOMPUTE_v291.md`.
212. `python3 priority485_v291_sha_recompute.py` - v291 SHA256 recomputation audit. Output: `priority485-v291-sha-recompute.csv`, `V291_SHA_RECOMPUTE_v292.md`.

## Definitions used in the summary

- 439,802 is the number of main/non-main candidate pairs produced by the spatial-grid candidate extraction in `check_cross.py`.
- 9,436 is the number of main/non-main candidate pairs whose axis-aligned bounding boxes overlap, as produced by the sweep/AABB candidate extraction. These are different candidate sets from different extraction methods; neither number is itself an intersection count.
- The 409 priority pairs produce 815 detailed detection records in `hits409-detail.csv`: 808 normal records and 7 boundary-classified records.
- Aggregating those 815 records by unique face pair gives 409 pairs: 404 pairs containing normal records and 5 boundary-only pairs.
- Boundary classification uses `min_bary < 1e-8`; it is a numerical classification, not proof of exact geometric boundary contact.
- Coordinate-shared means at least one exact vertex coordinate is common, regardless of vertex index. Coordinate-only means coordinate-shared with no common vertex index. Coordinates are compared as integers scaled by 1,000,000, with no tolerance.
- Duplicate-coordinate degeneracy means fewer than three distinct exact coordinates. Geometric zero area means the exact integer cross product is zero, including three distinct collinear coordinates. These are counted separately.
- Coplanar-or-collinear is exact plane/line membership, not parallelism alone. Triangle/triangle requires parallel normals and a vertex in the other plane; segment/triangle requires direction parallel to the plane and an endpoint in the plane; segment/segment requires parallel directions and a point on the other segment's line.
- Intersection-dimension classification of all 335,765 AABB candidates is complete. The cause and design intent of classified contacts are separate unresolved items.

## Limitations and unresolved items

The following remain unresolved and must not be treated as passed:

- Cause and design intent of segment-overlap intersections beyond ordinary shared-edge adjacency, including the 409-pair set, and whether the 656 degenerate faces are intended.
- Cause and design intent of coplanar, endpoint, edge, and vertex contacts whose existence and intersection dimension have been classified.
- Design intent of duplicate coordinates and the 656 zero-area faces.
- Cause and design intent of the 409 priority pairs.
- Within-region triangle intersections are covered in v243 for main/main and non-main/non-main AABB candidates, with 7 non-main/non-main pairs where the main classifier reports touching_only and the checker reports proper_crossing; neither classifier was changed in v243, so that disagreement remains unresolved. Implementation-level independence is not mathematical proof against a shared wrong definition.
- Formal adoption of the model.

Reproducing the 212 commands verifies these records and outputs; it does not by itself prove that the unresolved geometry is safe or complete.

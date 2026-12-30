# A06 individual evidence v257

Automatic correspondence and individual reading are separate columns/records. Label correctness unresolved; formal adoption pending.

Code conditions read individually: main classifier `priority413_exact_intersection.py` classify_points returns proper_crossing only if any of six seg_tri edge tests is 'proper', otherwise touching_only if any result exists. Checker `priority413_exact_intersection_check.py` classify_points returns proper_crossing when overlap interval lo<hi and reconstructed midpoint barycentric coordinates are strictly interior in both triangles, otherwise touching_only when lo==hi or midpoint not strictly interior both.

## Pair 1 faces 37398/37421
- v224 geometry endpoint1=(0/1,836269000/677,393000/1) endpoint2=(0/1,3241003000/2617,1036967000/2617) midpoint=(0/1,2191337502000/1771709,1032724000/2617)
- endpoint1 face1: v224 bary=2000/2031;31/2031;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint1 face2: v224 bary=31/2031;0/1;2000/2031 signs=+0+ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face1: v224 bary=0/1;617/2617;2000/2617 signs=0++ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face2: v224 bary=617/2617;2000/2617;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;touch;none;touch;none;touch; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

## Pair 2 faces 37399/37420
- v224 geometry endpoint1=(0/1,3241003000/2617,1036967000/2617) endpoint2=(0/1,7553054265/6094,397243/1) midpoint=(0/1,39517015293505/31895996,2076551931/5234)
- endpoint1 face1: v224 bary=2000/2617;617/2617;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint1 face2: v224 bary=0/1;2000/2617;617/2617 signs=0++ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face1: v224 bary=4243/6094;0/1;1851/6094 signs=+0+ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face2: v224 bary=1851/6094;4243/6094;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;none;touch;touch;touch;none; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

## Pair 3 faces 37400/37419
- v224 geometry endpoint1=(0/1,7553054265/6094,397243/1) endpoint2=(0/1,6408689011/5168,4113358599/10336) midpoint=(0/1,39044367637277/31493792,8219262247/20672)
- endpoint1 face1: v224 bary=4243/6094;1851/6094;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint1 face2: v224 bary=1851/6094;0/1;4243/6094 signs=+0+ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face1: v224 bary=0/1;6093/10336;4243/10336 signs=0++ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face2: v224 bary=6093/10336;4243/10336;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;touch;none;touch;none;touch; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

## Pair 4 faces 37401/37418
- v224 geometry endpoint1=(0/1,6408689011/5168,4113358599/10336) endpoint2=(0/1,1241000/1,399000/1) midpoint=(0/1,12822177011/10336,8237422599/20672)
- endpoint1 face1: v224 bary=4243/10336;6093/10336;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint1 face2: v224 bary=0/1;4243/10336;6093/10336 signs=0++ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face1: v224 bary=0/1;0/1;1/1 signs=00+ position=vertex; v224 comparison=vertex; v240=vertex; v226=vertex
- endpoint2 face2: v224 bary=1/1;0/1;0/1 signs=+00 position=vertex; v224 comparison=vertex; v240=vertex; v226=vertex
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;touch;touch;touch;touch;touch; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

## Pair 5 faces 37411/37424
- v224 geometry endpoint1=(0/1,1229000/1,387000/1) endpoint2=(0/1,7501340581/6094,388757/1) midpoint=(0/1,14990866581/12188,775757/2)
- endpoint1 face1: v224 bary=0/1;1/1;0/1 signs=0+0 position=vertex; v224 comparison=vertex; v240=vertex; v226=vertex
- endpoint1 face2: v224 bary=0/1;0/1;1/1 signs=00+ position=vertex; v224 comparison=vertex; v240=vertex; v226=vertex
- endpoint2 face1: v224 bary=4243/6094;0/1;1851/6094 signs=+0+ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face2: v224 bary=1851/6094;4243/6094;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;touch;touch;touch;touch;touch; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

## Pair 6 faces 37412/37423
- v224 geometry endpoint1=(0/1,7501340581/6094,388757/1) endpoint2=(0/1,669459103/542,1703653401/4336) midpoint=(0/1,1018176296073/825737,3389303753/8672)
- endpoint1 face1: v224 bary=4243/6094;1851/6094;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint1 face2: v224 bary=1851/6094;0/1;4243/6094 signs=+0+ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face1: v224 bary=0/1;93/4336;4243/4336 signs=0++ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face2: v224 bary=93/4336;4243/4336;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;touch;none;touch;none;touch; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

## Pair 7 faces 37413/37422
- v224 geometry endpoint1=(0/1,669459103/542,1703653401/4336) endpoint2=(0/1,836269000/677,393000/1) midpoint=(0/1,906481610731/733868,3407701401/8672)
- endpoint1 face1: v224 bary=4243/4336;93/4336;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint1 face2: v224 bary=0/1;4243/4336;93/4336 signs=0++ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face1: v224 bary=2000/2031;0/1;31/2031 signs=+0+ position=edge; v224 comparison=edge; v240=edge; v226=edge
- endpoint2 face2: v224 bary=31/2031;2000/2031;0/1 signs=++0 position=edge; v224 comparison=edge; v240=edge; v226=edge
- labels: v224 comparison main=touching_only checker=proper_crossing edge_results=touch;none;touch;touch;touch;none; v241 main_condition=no proper edge test -> main touching_only checker_condition=midpoint barycentric interior both -> checker proper_crossing main_label=touching_only checker_label=proper_crossing

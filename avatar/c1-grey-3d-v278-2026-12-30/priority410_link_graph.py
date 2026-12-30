import csv
from collections import Counter, defaultdict

rows=[]
with open('priority409-vertex-link.csv',newline='') as f:
    for r in csv.DictReader(f):
        v=int(r['vertex'])
        nodes=[int(x) for x in r['link_vertices'].split(';') if x]
        edges=[]
        for e in r['link_edges'].split(';'):
            if e:
                a,b=e.split('-'); edges.append((int(a),int(b)))
        deg=Counter({n:0 for n in nodes})
        adj=defaultdict(list)
        loops=0
        for a,b in edges:
            if a==b:
                loops+=1; deg[a]+=2; adj[a].append(b)
            else:
                deg[a]+=1; deg[b]+=1; adj[a].append(b); adj[b].append(a)
        seen=set(); comps=[]
        for n in nodes:
            if n in seen: continue
            stack=[n]; seen.add(n); comp=[]
            while stack:
                x=stack.pop(); comp.append(x)
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y); stack.append(y)
            ce=sum(1 for a,b in edges if a in set(comp))
            comps.append((sorted(comp),ce))
        pair_counts=Counter(tuple(sorted(e)) for e in edges if e[0]!=e[1])
        dup=sum(c-1 for c in pair_counts.values() if c>1)
        dvals=[deg[n] for n in nodes]
        isolated=sum(1 for d in dvals if d==0)
        d1=sum(1 for d in dvals if d==1); d2=sum(1 for d in dvals if d==2); d3=sum(1 for d in dvals if d>=3)
        if len(comps)==1 and len(nodes)>=2 and d1==2 and all(d==2 for d in dvals if d!=1) and loops==0 and dup==0:
            cls='path'
        elif len(comps)==1 and len(nodes)>=3 and all(d==2 for d in dvals) and loops==0 and dup==0:
            cls='cycle'
        else:
            cls='other'
        rows.append(dict(vertex=v,link_kind=r['link_kind'],nodes=nodes,edges=edges,deg=deg,comps=comps,loops=loops,dup=dup,isolated=isolated,d1=d1,d2=d2,d3=d3,cls=cls))

with open('priority410-link-graph.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['vertex','link_kind','link_vertex_count','link_edge_count','component_count','isolated_vertices','degree1_vertices','degree2_vertices','degree3plus_vertices','max_degree','self_loops','duplicate_edges'])
    for r in rows: w.writerow([r['vertex'],r['link_kind'],len(r['nodes']),len(r['edges']),len(r['comps']),r['isolated'],r['d1'],r['d2'],r['d3'],max(r['deg'].values(),default=0),r['loops'],r['dup']])
with open('priority410-link-graph-degree.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['vertex','degree_distribution'])
    for r in rows:
        c=Counter(r['deg'].values()); w.writerow([r['vertex'],';'.join(f'{d}:{c[d]}' for d in sorted(c))])
with open('priority410-link-graph-components.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['vertex','component_index','component_vertex_count','component_edge_count','component_vertices'])
    for r in rows:
        for i,(comp,ce) in enumerate(r['comps']): w.writerow([r['vertex'],i,len(comp),ce,';'.join(map(str,comp))])
with open('priority410-link-graph-classification.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['vertex','link_kind','classification'])
    for r in rows: w.writerow([r['vertex'],r['link_kind'],r['cls']])
cls=Counter(r['cls'] for r in rows); kinds=Counter(r['link_kind'] for r in rows)
summary=[('vertices',len(rows)),('open_vertices',kinds['open']),('closed_vertices',kinds['closed']),('path_vertices',cls['path']),('cycle_vertices',cls['cycle']),('other_vertices',cls['other']),('total_components',sum(len(r['comps']) for r in rows)),('total_self_loops',sum(r['loops'] for r in rows)),('total_duplicate_edges',sum(r['dup'] for r in rows)),('total_isolated_vertices',sum(r['isolated'] for r in rows)),('total_degree3plus_vertices',sum(r['d3'] for r in rows))]
with open('priority410-link-graph-summary.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['metric','value']); w.writerows(summary)
print(summary)

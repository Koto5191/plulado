import csv
from collections import Counter, defaultdict

checked=[]
with open('priority409-obj-face-records.csv',newline='') as f:
    for row in csv.DictReader(f): checked.append(int(row['obj_face']))
faces=[]
with open('c1-grey-3d-v290.obj') as f:
    for line in f:
        if line.startswith('f '): faces.append([int(t.split('/')[0]) for t in line.split()[1:4]])
incident=defaultdict(list)
for idx in checked:
    vs=faces[idx]
    for v in vs: incident[v].append(vs)

expected={}; exp_degree={}; exp_class={}; exp_comps=[]
for v in sorted(incident):
    nodes=set(); edges=[]
    for vs in incident[v]:
        others=[x for x in vs if x!=v]
        # degenerate face where center appears twice: remaining single vertex forms self-loop
        if len(others)==1: others=[others[0],others[0]]
        nodes.update(others); edges.append(tuple(others))
    nodes=sorted(nodes)
    deg={n:0 for n in nodes}; adj=defaultdict(set); loops=0
    for a,b in edges:
        if a==b: loops+=1; deg[a]+=2; adj[a].add(b)
        else: deg[a]+=1; deg[b]+=1; adj[a].add(b); adj[b].add(a)
    seen=set(); comps=[]
    for n in nodes:
        if n in seen: continue
        stack=[n]; seen.add(n); comp=[]
        while stack:
            x=stack.pop(); comp.append(x)
            for y in adj[x]:
                if y not in seen: seen.add(y); stack.append(y)
        comp=sorted(comp); ce=sum(1 for a,b in edges if a in set(comp)); comps.append((comp,ce))
    comps.sort(key=lambda c:c[0])
    pair_counts=Counter(tuple(sorted(e)) for e in edges if e[0]!=e[1])
    dup=sum(c-1 for c in pair_counts.values() if c>1)
    dvals=[deg[n] for n in nodes]
    d1=sum(1 for d in dvals if d==1); d2=sum(1 for d in dvals if d==2); d3=sum(1 for d in dvals if d>=3)
    isolated=sum(1 for d in dvals if d==0)
    kind='closed' if d1==0 else 'open'
    if len(comps)==1 and len(nodes)>=2 and d1==2 and all(d==2 for d in dvals if d!=1) and loops==0 and dup==0: cls='path'
    elif len(comps)==1 and len(nodes)>=3 and all(d==2 for d in dvals) and loops==0 and dup==0: cls='cycle'
    else: cls='other'
    expected[str(v)]={'vertex':str(v),'link_kind':kind,'link_vertex_count':str(len(nodes)),'link_edge_count':str(len(edges)),'component_count':str(len(comps)),'isolated_vertices':str(isolated),'degree1_vertices':str(d1),'degree2_vertices':str(d2),'degree3plus_vertices':str(d3),'max_degree':str(max(dvals,default=0)),'self_loops':str(loops),'duplicate_edges':str(dup)}
    c=Counter(dvals); exp_degree[str(v)]={'vertex':str(v),'degree_distribution':';'.join(f'{d}:{c[d]}' for d in sorted(c))}
    exp_class[str(v)]={'vertex':str(v),'link_kind':kind,'classification':cls}
    for i,(comp,ce) in enumerate(comps):
        exp_comps.append({'vertex':str(v),'component_index':str(i),'component_vertex_count':str(len(comp)),'component_edge_count':str(ce),'component_vertices':';'.join(map(str,comp))})

def load(path,key):
    actual={}; dups=0
    with open(path,newline='') as f:
        for row in csv.DictReader(f):
            k=row[key]
            if k in actual: dups+=1
            actual[k]=row
    return actual,dups

def compare(name,exp,path,key='vertex'):
    actual,dups=load(path,key)
    missing=len(set(exp)-set(actual)); extra=len(set(actual)-set(exp))
    mismatches=sum(1 for k in set(exp)&set(actual) if exp[k]!=actual[k])
    print(f'{name} missing={missing} extra={extra} mismatches={mismatches} duplicates={dups}')
    return missing+extra+mismatches+dups

total=0
total+=compare('main',expected,'priority410-link-graph.csv')
total+=compare('degree',exp_degree,'priority410-link-graph-degree.csv')
total+=compare('classification',exp_class,'priority410-link-graph-classification.csv')
# components as multiset of tuples
with open('priority410-link-graph-components.csv',newline='') as f: act_comps=list(csv.DictReader(f))
exp_set=Counter(tuple(sorted(r.items())) for r in exp_comps); act_set=Counter(tuple(sorted(r.items())) for r in act_comps)
cmiss=sum((exp_set-act_set).values()); cextra=sum((act_set-exp_set).values())
print(f'components missing={cmiss} extra={cextra} mismatches=0 duplicates=0'); total+=cmiss+cextra
cls=Counter(r['classification'] for r in exp_class.values()); kinds=Counter(r['link_kind'] for r in expected.values())
exp_summary={'vertices':str(len(expected)),'open_vertices':str(kinds['open']),'closed_vertices':str(kinds['closed']),'path_vertices':str(cls['path']),'cycle_vertices':str(cls['cycle']),'other_vertices':str(cls['other']),'total_components':str(sum(int(r['component_count']) for r in expected.values())),'total_self_loops':str(sum(int(r['self_loops']) for r in expected.values())),'total_duplicate_edges':str(sum(int(r['duplicate_edges']) for r in expected.values())),'total_isolated_vertices':str(sum(int(r['isolated_vertices']) for r in expected.values())),'total_degree3plus_vertices':str(sum(int(r['degree3plus_vertices']) for r in expected.values()))}
act_summary={}; sdups=0
with open('priority410-link-graph-summary.csv',newline='') as f:
    for row in csv.DictReader(f):
        if row['metric'] in act_summary: sdups+=1
        act_summary[row['metric']]=row['value']
smiss=len(set(exp_summary)-set(act_summary)); sextra=len(set(act_summary)-set(exp_summary)); smis=sum(1 for k in set(exp_summary)&set(act_summary) if exp_summary[k]!=act_summary[k])
print(f'summary missing={smiss} extra={sextra} mismatches={smis} duplicates={sdups}'); total+=smiss+sextra+smis+sdups
print('MATCH' if total==0 else 'MISMATCH')

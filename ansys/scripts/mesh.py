"""ASCII Fluent quadrilateral mesh of a truncated axisymmetric valve. x axial, y radial."""
import numpy as np
from collections import defaultdict
def mesh(k):
    def grid(keys,counts):
        return np.r_[np.concatenate([np.linspace(a,b,n*k,endpoint=False) for a,b,n in zip(keys,keys[1:],counts)]),keys[-1]]
    X=grid([-22,-18.04,-16.04,-16,-12,-10],[10,10,4,20,10])
    Y=grid([0,1,2,4,6,18],[5,8,20,10,24])
    nodes={}
    edges={}
    zones=defaultdict(list)
    cells=0
    aspect=[]
    for i,dx in enumerate(np.diff(X)):
        for j,dy in enumerate(np.diff(Y)):
            x=X[i]+dx/2
            y=Y[j]+dy/2
            if y>(6 if x<-16 else 2 if x<-12 else 18):continue
            if x>-18.04 and y<(4 if x<-16.04 else 1):continue
            cells+=1
            aspect.append(max(dx/dy,dy/dx))
            ids=[nodes.setdefault(pt,len(nodes)+1) for pt in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
            for a,b in zip(ids,ids[1:]+ids[:1]):
                if (b,a) in edges:zones[2].append((b,a,edges.pop((b,a)),cells))
                else:edges[a,b]=cells
    coords=list(nodes)
    for (a,b),c in edges.items():
        i,j=coords[a-1]
        m,n=coords[b-1]
        z=3 if i==m==0 else 4 if i==m==len(X)-1 else 5 if j==n==0 else 6
        zones[z].append((a,b,c,0))
    count=sum(map(len,zones.values()))
    assert len(nodes)-count+cells==1 and 2*len(zones[2])+len(edges)==4*cells
    with open(f'ansys/fluent/seat{k}.msh','w') as f:
        def put(line):print(line,file=f)
        put('(2 2)')
        put(f'(10 (0 1 {len(nodes):x} 0 2))')
        put(f'(12 (0 1 {cells:x} 0))')
        put(f'(13 (0 1 {count:x} 0))')
        put(f'(10 (1 1 {len(nodes):x} 1 2)(')
        for i,j in nodes:put(f'{X[i]*.001:.10g} {Y[j]*.001:.10g}')
        put('))')
        put(f'(12 (1 1 {cells:x} 1 3))')
        start=1
        for z,bc,name in [(2,2,'interior'),(3,4,'pressure-inlet'),(4,5,'pressure-outlet'),(5,37,'axis'),(6,3,'wall')]:
            end=start+len(zones[z])-1
            put(f'(13 ({z:x} {start:x} {end:x} {bc:x} 2)(')
            for face in zones[z]:put(' '.join(format(v,'x') for v in face))
            put('))')
            put(f'(45 ({z} {name} {name}-seat)())')
            start=end+1
        put('(45 (1 fluid nitrogen)())')
    print(k,cells,len(nodes),count,4*k,max(aspect),sep=',')
print('level,cells,nodes,faces,gap_cells,max_aspect')
for k in (1,2,3):mesh(k)

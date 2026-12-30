"""Run from repository root. Dimensions mm. Closed datum with optional open flow solid."""
import cadquery as cq, math, csv, os
from itertools import combinations
from reg.model import a,b,h,diam,wire,coil,x0
W=cq.Workplane
def tube(r,z,end,ri=0):
    w=W('XY',origin=(0,0,z)).circle(r)
    if ri:w=w.circle(ri)
    return w.extrude(end-z)
def side(r,z):
    return W('YZ',origin=(0,0,z)).circle(r).extrude(32)
def pattern(n,r):
    return [(r*math.cos(i*2*math.pi/n),r*math.sin(i*2*math.pi/n),0) for i in range(n)]
bolts=[(-y,x,z) for x,y,z in pattern(6,25)]
def drill(w,pts,r,z,end):
    for pt in pts:w=w.cut(tube(r,z,end).translate(pt))
    return w
H=h*1000
body=tube(29,-26,0).cut(tube(6,-27,-16)).cut(tube(5,-16,-14)).cut(tube(2,-14,-12)).cut(tube(18,-12,1)).cut(side(1.5,-4))
body=drill(body,bolts,2.2,-27,1).cut(tube(20.3,-.8,1,18.7))
bonnet=drill(tube(29,H,H+5),bolts,2.2,0,6).union(tube(15,H+5,H+28))
bonnet=bonnet.cut(tube(18,-1,H+3)).cut(tube(11,2,H+24)).cut(tube(1,24,30))
guide=drill(tube(18,-9,-7,1.05),pattern(6,10),4,-10,-6)
def spring():
    r=coil*500
    w=wire*500
    length=22-2*w
    path=cq.Wire.makeHelix(length/8,length,r)
    return W('XZ',origin=(r,0,H+2+w)).circle(w).sweep(path.translate((0,0,H+2+w)),isFrenet=True)
parts={}
def add(name,shape,mat,offset,pts=[(0,0,0)]):
    assert shape.val().isValid() and len(shape.solids().vals())==1,name
    parts[name]=(shape,mat,offset,pts)
add('body',body,'316L',0)
add('seat',tube(5,-16,-14,diam*500),'PEEK',-12)
add('poppet',tube(4,-18,-16,1),'316L',-24)
add('stem',tube(1,-18,0),'17-4PH',-45)
add('guide',guide,'bronze',13)
add('face_seal',W('XZ').moveTo(19.5,-.4).ellipse(.625,.4).revolve(360,(0,0),(0,1)),'FKM',10)
add('diaphragm',tube(21,0,H),'301 spring',16)
add('button',tube(4,H,H+1).union(tube(9,H+1,H+2)),'316L',23)
add('spring',spring(),'17-7PH',30)
add('bonnet',bonnet,'316L',64)
add('bolt',tube(2,-31,H+5).union(W('XY',origin=(0,0,H+5)).polygon(6,8).extrude(3)),'A4',81,bolts)
add('nut',W('XY',origin=(0,0,-30)).polygon(6,8).circle(2).extrude(4),'A4',-14,bolts)
folder='cad/step_exports/'
asm=cq.Assembly(name='N2')
items=[]
with open('cad/BOM.csv','w') as f:
    out=csv.writer(f)
    out.writerow(['part','qty','candidate','volume_each_mm3','exploded_dz_mm'])
    for name,(w,mat,dz,pts) in parts.items():
        path=folder+name+'.step'
        cq.exporters.export(w,path)
        v=w.val().Volume()
        check=cq.importers.importStep(path).val()
        assert check.isValid() and abs(check.Volume()/v-1)<.001,name
        out.writerow([name,len(pts),mat,round(v,4),dz])
        for i,pt in enumerate(pts):
            tag=name+str(i)
            asm.add(w,loc=cq.Location(cq.Vector(*pt)),name=tag)
            items.append((tag,w.translate(pt).val()))
for (i,s),(j,t) in combinations(items,2):
    if "spring0" in (i,j):continue
    if not s.BoundingBox().isInside(t.BoundingBox()) and (s.BoundingBox().zmax<t.BoundingBox().zmin-1e-6 or t.BoundingBox().zmax<s.BoundingBox().zmin-1e-6):continue
    vol=s.intersect(t).Volume()
    assert vol<1e-5,(i,j,vol)
print("pair screen complete",flush=True)
asm.export(folder+'regulator.step')
back=cq.importers.importStep(folder+'regulator.step')
print('assembly solids',len(back.solids().vals()),'valid',back.val().isValid())
assert len(back.solids().vals())==len(items) and back.val().isValid()
# Open wetted volume, nominal flat lid approximation
lift=x0*1000
fluid=tube(6,-26,-16).union(tube(2,-16,-12)).union(tube(18,-12,0)).union(W('YZ',origin=(0,0,-4)).circle(1.5).extrude(29))
fluid=fluid.cut(guide).cut(tube(1,-18-lift,1)).cut(tube(4,-18-lift,-16-lift))
assert fluid.val().isValid() and len(fluid.solids().vals())==1
cq.exporters.export(fluid,'ansys/fluent/wetted.step')
print('wetted mm3',fluid.val().Volume())

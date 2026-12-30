"""Create display tessellations from STEP. Run before render.py."""
import cadquery as cq, csv, math,json
meshes=[]
for row in csv.DictReader(open('cad/BOM.csv')):
    name=row['part']
    w=cq.importers.importStep('cad/step_exports/'+name+'.step')
    for mode in ['section','exploded']:
        part=w
        if mode=='section' and name in ['body','bonnet','guide','seat','face_seal','poppet','button','diaphragm']:
            part=w.cut(cq.Workplane().box(80,80,100).translate((0,-40,0)))
        v,t=part.val().tessellate(.015,.15)
        for i in range(int(row['qty'])):
            x,y,z=0,0,0
            if int(row['qty'])>1:
                x,y=-25*math.sin(i*math.pi/3),25*math.cos(i*math.pi/3)
                if mode=='section' and y<0:continue
            if mode=='exploded':z=float(row['exploded_dz_mm'])
            meshes.append([mode,name,[x,y,z],[p.toTuple() for p in v],t])
json.dump(meshes,open('/tmp/n2mesh.json','w'))

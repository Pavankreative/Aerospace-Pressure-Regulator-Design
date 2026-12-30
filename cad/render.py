import bpy as B,json,mathutils,os
V=mathutils.Vector
B.ops.wm.read_factory_settings(use_empty=True)
s=B.context.scene
s.render.engine='CYCLES'
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=91
s.cycles.samples=28
s.cycles.use_denoising=False
s.render.resolution_x=1400
s.render.resolution_y=1150
s.world=B.data.worlds.new("studio")
s.world.color=(.10,.14,.19)
B.ops.object.camera_add()
cam=s.camera=B.context.object
cam.data.type='ORTHO'
cam.data.clip_end=2000
for pos in [(40,-70,100),(-80,-20,60),(5,60,90)]:
    B.ops.object.light_add(type='AREA',location=pos)
    l=B.context.object
    l.rotation_euler=(-V(pos)).to_track_quat('-Z','Y').to_euler()
    l.data.energy=130000
    l.data.size=65
for mode,name,pos,v,t in json.load(open('/tmp/n2mesh.json')):
    m=B.data.meshes.new(name)
    m.from_pydata(v,[],t)
    obj=B.data.objects.new(mode+name,m)
    s.collection.objects.link(obj)
    obj.location=pos
    mat=B.data.materials.new(name)
    col={'bonnet':(.13,.35,.48),'body':(.24,.45,.56),'guide':(.61,.31,.08),'spring':(.94,.53,.12),'diaphragm':(.85,.17,.06),'seat':(.05,.63,.51),'face_seal':(.02,.02,.02),'poppet':(.84,.22,.05)}.get(name,(.6,.66,.71))
    mat.diffuse_color=(*col,1)
    mat.metallic=.45
    mat.roughness=.31
    m.materials.append(mat)
for mode,scale,z,eye in [('section',87,0,(42,-220,50)),('exploded',220,17,(95,-200,67))]:
    for ob in s.objects:
        if ob.type=='MESH':ob.hide_render=not ob.name.startswith(mode)
    cam.location=V(eye)+V((0,0,z))
    cam.rotation_euler=(-V(eye)).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=scale
    s.render.filepath=os.path.abspath('figures/'+mode+'.jpg')
    B.ops.render.render(write_still=True)

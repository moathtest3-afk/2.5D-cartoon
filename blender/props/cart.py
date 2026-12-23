# العربانة ذات الشراع: تنبني ببلندر وتطلع GLB
import bpy, math, os
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(name, hexc):
    m = bpy.data.materials.new(name); m.use_nodes = True
    c = [(int(hexc[i:i+2], 16)/255)**2.2 for i in (0, 2, 4)]
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1); return m
wood, dark, iron, cloth, red = mat('wood','b9783f'), mat('dark','6e4526'), mat('iron','4a4650'), mat('cloth','f3e6c6'), mat('red','c9543c')
def cube(x,y,z, sx,sy,sz, m, bev=0.02, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x,y,z), rotation=rot); o = bpy.context.object; o.scale = (sx,sy,sz)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    b = o.modifiers.new('b','BEVEL'); b.width = bev; b.segments = 2; o.data.materials.append(m); return o
def cyl(x,y,z, r, d, m, rot=(0,0,0), v=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=(x,y,z), rotation=rot); o = bpy.context.object; o.data.materials.append(m); return o
# Blender Z-up; -Y = front
for i in range(6): cube(-0.5+i*0.2, 0, 0.55, 0.19, 1.6, 0.07, wood if i%2 else dark)
for s in (-1,1):
    cube(s*0.62, 0, 0.84, 0.06, 1.62, 0.1, dark); cube(s*0.62, 0, 0.66, 0.06, 1.62, 0.1, wood)
    for y in (-0.75,-0.25,0.25,0.75): cube(s*0.62, y, 0.72, 0.08, 0.08, 0.36, dark)
cube(0, 0.8, 0.76, 1.3, 0.07, 0.34, wood); cube(0,-0.8,0.68,1.3,0.07,0.18, red)
for s in (-1,1):
    for y in (-0.55, 0.55):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.34, minor_radius=0.06, location=(s*0.75, y, 0.34), rotation=(0, math.pi/2, 0)); o = bpy.context.object; o.data.materials.append(iron); o.name = 'wheel'
        for k in range(4): cube(s*0.75, y, 0.34, 0.04, 0.66, 0.05, wood, 0.01, (k*math.pi/4,0,0))
        cyl(s*0.78, y, 0.34, 0.08, 0.14, dark, (0, math.pi/2, 0))
# mast + sail
cyl(0, 0.68, 1.75, 0.045, 2.4, dark); cube(0, 0.68, 2.82, 1.45, 0.06, 0.06, dark); cube(0,0.68,1.55,1.45,0.05,0.05,dark)
nx, nz = 14, 10; V=[]; F=[]
for j in range(nz+1):
    for i in range(nx+1):
        u=i/nx; w=j/nz; V.append(((u-0.5)*1.38, 0.66-0.32*math.sin(math.pi*u)*math.sin(math.pi*w*0.8+0.3), 1.58+w*1.2))
for j in range(nz):
    for i in range(nx): a=j*(nx+1)+i; F.append((a,a+1,a+nx+2,a+nx+1))
me = bpy.data.meshes.new('sail'); me.from_pydata(V,[],F); me.materials.append(cloth); me.materials.append(red)
for p in me.polygons: p.material_index = 1 if (p.index % nx) in (4,9) else 0
so = bpy.data.objects.new('sail', me); bpy.context.collection.objects.link(so)
bpy.ops.export_scene.gltf(filepath=os.path.expanduser('~/c25d/x/web/models/cart.glb'), export_format='GLB', export_apply=True, export_yup=True)

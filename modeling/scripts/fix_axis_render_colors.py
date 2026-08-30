import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
colors={'X':(1,0,0,1),'Y':(0,1,0,1),'Z':(0,0,1,1)}
for axis,c in colors.items():
 m=bpy.data.materials.get('axis_'+axis)
 if not m: continue
 m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 if bs:
  bs.inputs['Base Color'].default_value=c
  if 'Emission Color' in bs.inputs: bs.inputs['Emission Color'].default_value=c
  if 'Emission Strength' in bs.inputs: bs.inputs['Emission Strength'].default_value=1.5
 m.diffuse_color=c
# Make helper meshes renderable
for o in bpy.data.objects:
 if o.name.startswith('axis_') and o.type=='MESH': o.hide_render=False
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

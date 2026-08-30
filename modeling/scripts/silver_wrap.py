import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
o=bpy.data.objects.get('cart_body_visual')
if o:
 for m in o.data.materials:
  if not m or m.name not in {'body','bumpers'}: continue
  m.use_nodes=True; bs=m.node_tree.nodes.get('Principled BSDF')
  if bs:
   bs.inputs['Base Color'].default_value=(0.55,0.58,0.62,0.2)
   bs.inputs['Metallic'].default_value=0.85
   bs.inputs['Roughness'].default_value=0.24
  m.diffuse_color=(0.55,0.58,0.62,0.2)
  try: m.surface_render_method='DITHERED'
  except: pass
bpy.context.scene['body_wrap']='silver metallic'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

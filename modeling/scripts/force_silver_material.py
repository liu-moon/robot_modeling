import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
m=bpy.data.materials.get('body')
if m and m.use_nodes:
 n=m.node_tree; bs=n.nodes.get('Principled BSDF')
 if bs:
  # Remove camouflage texture connection from the body color input.
  for link in list(bs.inputs['Base Color'].links): n.links.remove(link)
  bs.inputs['Base Color'].default_value=(0.48,0.52,0.58,1.0)
  bs.inputs['Metallic'].default_value=.9
  bs.inputs['Roughness'].default_value=.22
  if 'Coat Weight' in bs.inputs: bs.inputs['Coat Weight'].default_value=.25
 # remove likely image-driven roughness/color links while retaining normal/bump detail
 for socket in ['Roughness','Metallic']:
  for link in list(bs.inputs[socket].links): n.links.remove(link)
# retain opacity driver on material diffuse color; rendered body is opaque by default material alpha
m.diffuse_color=(.48,.52,.58,.2)
bpy.context.scene['body_wrap']='original metallic silver; camouflage color textures disconnected'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

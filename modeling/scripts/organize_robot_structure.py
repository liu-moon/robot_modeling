import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
files=['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']

def collection(name,parent):
 c=bpy.data.collections.get(name) or bpy.data.collections.new(name)
 if c.name not in parent.children: parent.children.link(c)
 return c
for rel in files:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 scene=bpy.context.scene; master=scene.collection
 robot=collection('Robot',master); links=collection('Links',robot); visuals=collection('Visuals',robot); axes=collection('Coordinate_Visualization',robot); refs=collection('References',master)
 # Controller for display-only settings.
 ctl=bpy.data.objects.get('axis_visual_settings')
 if not ctl:
  ctl=bpy.data.objects.new('axis_visual_settings',None); axes.objects.link(ctl)
 ctl['axis_size']=5.0; ctl.id_properties_ui('axis_size').update(min=.1,max=5.,soft_min=.1,soft_max=3.)
 # Move objects to logical collections without changing transforms or parenting.
 for o in list(bpy.data.objects):
  if o==ctl: continue
  if o.name.startswith('axis_') or o.name.startswith('axis_visual_'): dest=axes
  elif o.name=='Tesla Cybertruck': dest=refs
  elif o.name=='cart_body_visual' or o.name.endswith('_wheel_visual'): dest=visuals
  elif o.name in {'base_link','base_link.001'} or o.name.endswith('_wheel_link') or o.name.endswith('_wheel_joint'): dest=links
  else: continue
  for c in list(o.users_collection): c.objects.unlink(o)
  dest.objects.link(o)
 # Retarget axis-size drivers to the dedicated controller.
 base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
 for o in bpy.data.objects:
  if o.name.startswith('axis_') and o.animation_data:
   for fc in o.animation_data.drivers:
    for var in fc.driver.variables:
     if var.name=='axis_size':
      var.targets[0].id=ctl; var.targets[0].data_path='["axis_size"]'
 bpy.context.scene['structure']='Robot/Links, Robot/Visuals, Robot/Coordinate_Visualization, References'
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

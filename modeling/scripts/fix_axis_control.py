import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
base=bpy.data.objects.get('base_link') or bpy.data.objects.get('base_link.001')
if not base:
    base=bpy.data.objects.new('base_link',None); bpy.context.collection.objects.link(base)
base['axis_size']=1.0
base.id_properties_ui('axis_size').update(min=0.1,max=5.0,soft_min=0.1,soft_max=3.0)
# Reassign all axis drivers to the actual base object
for o in bpy.data.objects:
 if o.name.startswith('axis_'):
  for fc in o.animation_data.drivers if o.animation_data else []:
   for var in fc.driver.variables:
    if var.name=='axis_size':
     var.targets[0].id=base; var.targets[0].data_path='["axis_size"]'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

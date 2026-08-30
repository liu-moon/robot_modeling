import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
# Make base helper arrows use the same axis_size driver behavior as wheel helpers.
for o in bpy.data.objects:
 if o.name.startswith('axis_base_link_'):
  loc=tuple(o.location); scl=tuple(o.scale)
  for i,val in enumerate(loc):
   fc=o.driver_add('location',i); fc.driver.expression='axis_size*%0.9f'%val
   v=fc.driver.variables.new(); v.name='axis_size'; v.type='SINGLE_PROP'; v.targets[0].id=base; v.targets[0].data_path='["axis_size"]'
  for i,val in enumerate(scl):
   fc=o.driver_add('scale',i); fc.driver.expression='axis_size*%0.9f'%val
   v=fc.driver.variables.new(); v.name='axis_size'; v.type='SINGLE_PROP'; v.targets[0].id=base; v.targets[0].data_path='["axis_size"]'
# Document distinction: frames are empties; arrows are helper geometry only.
bpy.context.scene['axis_size_note']='axis_size scales only colored helper arrows; URDF coordinate frames/joint origins are unchanged.'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

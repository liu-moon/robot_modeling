import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
for o in bpy.data.objects:
 if o.name.startswith('axis_'):
  loc=tuple(o.location)
  for i,val in enumerate(loc):
   fc=o.driver_add('location',i)
   fc.driver.expression='axis_size*%0.9f' % val
   v=fc.driver.variables.new(); v.name='axis_size'; v.type='SINGLE_PROP'
   base=bpy.data.objects.get('base_link') or bpy.data.objects.get('base_link.001')
   v.targets[0].id=base; v.targets[0].data_path='["axis_size"]'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
sc=bpy.context.scene
sc['car_opacity']=1.0
sc['axis_size']=1.0
body=bpy.data.objects.get('cart_body_visual')
base=bpy.data.objects.get('base_link')
if body: body['car_opacity']=1.0
if base: base['axis_size']=1.0
# body material alpha drivers
if body:
 for mat in body.data.materials:
  if not mat: continue
  mat.diffuse_color[3]=1.0
  try: mat.surface_render_method='DITHERED'
  except: pass
  # Drive viewport material alpha
  fc=mat.driver_add('diffuse_color',3); fc.driver.expression='car_opacity'; fc.driver.variables.new().name='car_opacity'; v=fc.driver.variables[-1]; v.type='SINGLE_PROP'; v.targets[0].id=body; v.targets[0].data_path='["car_opacity"]'
# axis helpers scale drivers
for o in bpy.data.objects:
 if o.name.startswith('axis_'):
  fc=o.driver_add('scale',0); fc.driver.expression='axis_size'; v=fc.driver.variables.new(); v.name='axis_size'; v.type='SINGLE_PROP'; v.targets[0].id=base; v.targets[0].data_path='["axis_size"]'
  for i in [1,2]:
   fc=o.driver_add('scale',i); fc.driver.expression='axis_size'; v=fc.driver.variables.new(); v.name='axis_size'; v.type='SINGLE_PROP'; v.targets[0].id=base; v.targets[0].data_path='["axis_size"]'
# store instructions as text in the blend
text=bpy.data.texts.get('CONTROL_INSTRUCTIONS') or bpy.data.texts.new('CONTROL_INSTRUCTIONS')
text.clear(); text.write('Scene custom properties: car_opacity (0.0-1.0), axis_size (0.1-5.0). Edit these in Scene Properties > Custom Properties.\n')
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

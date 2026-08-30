import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
body=bpy.data.objects.get('cart_body_visual'); base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
if body:
 body['car_opacity']=0.2
 for m in body.data.materials:
  if m: m.diffuse_color[3]=0.2
if base: base['axis_size']=5.0
# Group each frame's colored arrow pieces under one helper object.
frames={'base_link':base,'front_left_wheel_link':bpy.data.objects.get('front_left_wheel_link'),'front_right_wheel_link':bpy.data.objects.get('front_right_wheel_link'),'rear_left_wheel_link':bpy.data.objects.get('rear_left_wheel_link'),'rear_right_wheel_link':bpy.data.objects.get('rear_right_wheel_link')}
for key,frame in frames.items():
 if not frame: continue
 root_name='axis_visual_'+key
 root=bpy.data.objects.get(root_name)
 if not root:
  root=bpy.data.objects.new(root_name,None); bpy.context.collection.objects.link(root)
 root.parent=frame; root.location=(0,0,0); root.rotation_euler=(0,0,0); root.scale=(1,1,1)
 for o in list(bpy.data.objects):
  if o.name.startswith('axis_'+key+'_'):
   mw=o.matrix_world.copy(); o.parent=root; o.matrix_world=mw
bpy.context.scene['default_car_opacity']=0.2
bpy.context.scene['default_axis_size']=5.0
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

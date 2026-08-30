import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
body=bpy.data.objects.get('cart_body_visual'); base=bpy.data.objects.get('base_link')
if body:
 body['car_opacity']=1.0; ui=body.id_properties_ui('car_opacity'); ui.update(min=0.0,max=1.0,soft_min=0.0,soft_max=1.0)
if base:
 base['axis_size']=1.0; ui=base.id_properties_ui('axis_size'); ui.update(min=0.1,max=5.0,soft_min=0.1,soft_max=3.0)
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

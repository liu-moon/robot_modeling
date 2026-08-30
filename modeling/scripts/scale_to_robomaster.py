import bpy
from pathlib import Path
FACTOR=0.1016/1.0233
FILES=['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']
for filename in FILES:
 bpy.ops.wm.open_mainfile(filepath=str(Path(__file__).resolve().parents[2]/filename))
 body=bpy.data.objects.get('cart_body_visual')
 if body: body.scale*=FACTOR
 base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
 if base: base.scale*=FACTOR
 for n in ['front_left_wheel_link','front_right_wheel_link','rear_left_wheel_link','rear_right_wheel_link']:
  o=bpy.data.objects.get(n)
  if o: o.location*=FACTOR; o.scale*=FACTOR
 # Keep display arrows readable after shrinking the physical robot.
 for o in bpy.data.objects:
  if o.name.startswith('axis_visual_'): o.scale=(1/FACTOR,1/FACTOR,1/FACTOR)
 bpy.context.scene['robomaster_wheel_diameter_m']=0.1016
 bpy.context.scene['vehicle_scale_factor']=FACTOR
 bpy.context.scene['dimensions_note']='Cybertruck body and wheel locations scaled consistently to real RoboMaster EP wheel diameter.'
 bpy.ops.wm.save_as_mainfile(filepath=str(Path(__file__).resolve().parents[2]/filename))

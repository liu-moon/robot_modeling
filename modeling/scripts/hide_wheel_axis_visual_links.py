import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
wheel_axis_links=['axis_visual_front_left_wheel_link','axis_visual_front_right_wheel_link','axis_visual_rear_left_wheel_link','axis_visual_rear_right_wheel_link']
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 for name in wheel_axis_links:
  o=bpy.data.objects.get(name)
  if o: o.hide_viewport=True; o.hide_render=True
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

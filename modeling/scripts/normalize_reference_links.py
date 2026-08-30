import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 o=bpy.data.objects.get('Tesla Cybertruck')
 if o:
  o.scale=(1.0,1.0,1.0)
  o['note']='Reference/root empty normalized; does not affect ROS link dimensions.'
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

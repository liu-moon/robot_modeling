import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 for o in bpy.data.objects:
  if o.name=='base_link.001' or o.name=='base_link' or o.name.endswith('_wheel_joint'):
   o.hide_viewport=True
   o.hide_render=True
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

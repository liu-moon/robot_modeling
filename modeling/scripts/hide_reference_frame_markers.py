import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 for o in bpy.data.objects:
  if o.type=='EMPTY' and not o.name.startswith('axis_visual_'):
   o.hide_set(True)
   o.hide_render=True
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

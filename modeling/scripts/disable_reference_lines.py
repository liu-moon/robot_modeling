import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 for o in bpy.data.objects:
  if o.type=='EMPTY' and not o.name.startswith('axis_visual_'):
   o.empty_display_type='CUBE'; o.empty_display_size=.02; o.show_axis=False
 bpy.context.scene['axis_display_note']='Black reference/relationship lines disabled; colored arrow helpers are the only axis visualization.'
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

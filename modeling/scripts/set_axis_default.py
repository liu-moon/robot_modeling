import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
 if base:
  base['axis_size']=1.0
  base.id_properties_ui('axis_size').update(min=.1,max=5.,soft_min=.1,soft_max=3.)
  # Set the default viewing frame to the normal, fully assembled state.
  bpy.context.scene.frame_set(1)
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

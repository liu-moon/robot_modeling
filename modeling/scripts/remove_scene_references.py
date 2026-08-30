import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[2]
for rel in ['assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart_three_stage.blend']:
 bpy.ops.wm.open_mainfile(filepath=str(root/rel))
 ref=bpy.data.collections.get('References')
 if ref:
  for o in list(ref.objects): bpy.data.objects.remove(o,do_unlink=True)
  bpy.data.collections.remove(ref)
 bpy.ops.wm.save_as_mainfile(filepath=str(root/rel))

import bpy, bmesh
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
for filename,outname in [('assets/modeling/mecanum_cybercart.blend','assets/modeling/mecanum_cybercart.blend'),('assets/modeling/mecanum_cybercart_three_stage.blend','assets/modeling/mecanum_cybercart_three_stage.blend')]:
 path=ROOT/filename
 bpy.ops.wm.open_mainfile(filepath=str(path))
 body=bpy.data.objects.get('cart_body_visual')
 if body:
  remove={i for i,m in enumerate(body.data.materials) if m and m.name.lower() in {'wheels/rims','tyre'}}
  bm=bmesh.new(); bm.from_mesh(body.data)
  bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in remove],context='FACES')
  bm.to_mesh(body.data); bm.free(); body.data.update()
  body['original_wheels_removed']=True
 bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/outname))

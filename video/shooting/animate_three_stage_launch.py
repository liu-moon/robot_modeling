import bpy, math
from mathutils import Vector
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'assets/modeling/mecanum_cybercart_launch.blend'))
scene=bpy.context.scene; scene.frame_start=1; scene.frame_end=480; scene.render.resolution_percentage=50
# Remove studio baffle panels that obstruct the camera; retain the floor.
for o in list(bpy.data.objects):
 if o.name.startswith('launch_backdrop'): bpy.data.objects.remove(o, do_unlink=True)
wheel_pos={'front_left_wheel_link':(1.807,.903,-.457),'front_right_wheel_link':(1.807,-.91,-.457),'rear_left_wheel_link':(-2.01,.903,-.457),'rear_right_wheel_link':(-2.01,-.91,-.457)}
for n,p in wheel_pos.items():
 o=bpy.data.objects.get(n)
 if not o: continue
 for f in (1,96): o.location=p; o.keyframe_insert('location',frame=f)
 o.location=(p[0]*1.38,p[1]*1.65,p[2]-.15); o.keyframe_insert('location',frame=150)
 o.keyframe_insert('location',frame=180); o.location=p; o.keyframe_insert('location',frame=220); o.keyframe_insert('location',frame=240)
cam=bpy.data.objects.get('camera_launch'); cam.rotation_mode='XYZ'
target=bpy.data.objects.get('launch_camera_target')
if target:
 for c in list(cam.constraints): cam.constraints.remove(c)
 con=cam.constraints.new('TRACK_TO'); con.target=target; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
def point(loc): cam.location=loc
for f,loc in [(1,(8,-9,3.8)),(96,(8,-9,3.8)),(150,(10,-11,5.4)),(220,(8,-9,3.8)),(240,(8,-9,3.8))]:
 point(loc); cam.keyframe_insert('location',frame=f)
for f in range(241,481,40):
 a=(f-241)/240*2*math.pi; point((10*math.cos(a),10*math.sin(a),4.0)); cam.keyframe_insert('location',frame=f)
body=bpy.data.objects.get('cart_body_visual')
if body:
 for m in body.data.materials:
  if m and m.name=='body' and m.use_nodes:
   bs=m.node_tree.nodes.get('Principled BSDF')
   if bs and 'Alpha' in bs.inputs:
    bs.inputs['Alpha'].default_value=1.0; bs.inputs['Alpha'].keyframe_insert('default_value',frame=240); bs.inputs['Alpha'].default_value=.12; bs.inputs['Alpha'].keyframe_insert('default_value',frame=480)
    try: m.surface_render_method='DITHERED'
    except: pass
base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
if base:
 base['axis_size']=0.05; base.keyframe_insert(data_path='["axis_size"]',frame=240)
 base['axis_size']=5.0; base.keyframe_insert(data_path='["axis_size"]',frame=480)
scene.render.image_settings.file_format='PNG'; scene.render.filepath=str(ROOT/'video/renders/three_stage/frame_')
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'assets/modeling/mecanum_cybercart_three_stage.blend'))
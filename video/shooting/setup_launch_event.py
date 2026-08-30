import bpy, math
from mathutils import Vector
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'assets/modeling/mecanum_cybercart.blend'))
# Clear old launch-event helpers
for o in list(bpy.data.objects):
 if o.name.startswith(('launch_','camera_launch')): bpy.data.objects.remove(o,do_unlink=True)
# World
w=bpy.context.scene.world or bpy.data.worlds.new('Launch World'); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.006,0.008,0.012,1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.12
# Materials
def mat(name,color,metal=0,rough=.4):
 m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value=(*color,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; return m
floor_mat=mat('launch_floor',(0.018,0.022,0.03),.25,.24)
# Floor and curved-feeling stage
bpy.ops.mesh.primitive_plane_add(size=40, location=(0,0,-1.0)); floor=bpy.context.object; floor.name='launch_stage_floor'; floor.data.materials.append(floor_mat)
# backdrop panels
for y in (4,-4):
 bpy.ops.mesh.primitive_plane_add(size=16, location=(0,y,4), rotation=(math.pi/2,0,0)); bpy.context.object.name='launch_backdrop'; bpy.context.object.data.materials.append(floor_mat)
# lights
def area(name,loc,energy,size,color):
 bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.name=name; l.data.energy=energy; l.data.shape='DISK'; l.data.size=size; l.data.color=color; return l
def aim(o,pt=(0,0,0)):
 o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
for args in [('launch_key',(-4,-5,6),1500,5,(1.0,.86,.7)),('launch_fill',(4,-3,3),900,4,(.65,.8,1.0)),('launch_rim',(3,4,4),1800,3,(.45,.65,1.0)),('launch_top',(0,0,8),1100,4,(1,.95,.85))]:
 l=area(*args); aim(l,(0,0,0))
# camera and target
bpy.ops.object.empty_add(type='PLAIN_AXES',location=(0,0,0)); target=bpy.context.object; target.name='launch_camera_target'
bpy.ops.object.camera_add(location=(8,-9,3.8)); cam=bpy.context.object; cam.name='camera_launch'; cam.data.lens=52; cam.data.sensor_width=36; aim(cam,(0,0,0)); bpy.context.scene.camera=cam
# slow premium orbit
scene=bpy.context.scene; scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=50; scene.render.fps=24; scene.frame_start=1; scene.frame_end=240
scene.render.image_settings.file_format='PNG'; scene.render.filepath=str(ROOT/'video/renders/launch_frames/frame_')
cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=cam.rotation_euler.to_quaternion(); cam.keyframe_insert('location',frame=1); cam.keyframe_insert('rotation_quaternion',frame=1); cam.location=(7,7,3.2); aim(cam,(0,0,0)); cam.rotation_quaternion=cam.rotation_euler.to_quaternion(); cam.keyframe_insert('location',frame=240); cam.keyframe_insert('rotation_quaternion',frame=240)
scene.render.film_transparent=False
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'assets/modeling/mecanum_cybercart_launch.blend'))

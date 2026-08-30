import bpy, math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
# remove previous axis helpers
for o in list(bpy.data.objects):
    if o.name.startswith('axis_'): bpy.data.objects.remove(o, do_unlink=True)
# materials
colors={'X':(1,0,0,1),'Y':(0,1,0,1),'Z':(0,0,1,1)}
mats={}
for axis,c in colors.items():
 m=bpy.data.materials.get('axis_'+axis) or bpy.data.materials.new('axis_'+axis); m.diffuse_color=c; mats[axis]=m
# axis arrow along local axis, length 0.28m
for parent_name in ['base_link','front_left_wheel_link','front_right_wheel_link','rear_left_wheel_link','rear_right_wheel_link']:
 p=bpy.data.objects.get(parent_name)
 if not p: continue
 for axis,vec in [('X',(1,0,0)),('Y',(0,1,0)),('Z',(0,0,1))]:
  # cylinder centered halfway, default along Z
  bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.008, depth=.22, location=Vector(vec)*.11)
  shaft=bpy.context.object; shaft.name='axis_'+parent_name+'_'+axis+'_shaft'; shaft.parent=p; shaft.location=Vector(vec)*.11; shaft.data.materials.append(mats[axis])
  shaft.rotation_mode='QUATERNION'; shaft.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(vec))
  bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=.022, radius2=0, depth=.06, location=Vector(vec)*.25)
  tip=bpy.context.object; tip.name='axis_'+parent_name+'_'+axis+'_tip'; tip.parent=p; tip.location=Vector(vec)*.25; tip.data.materials.append(mats[axis]); tip.rotation_mode='QUATERNION'; tip.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(vec))
bpy.context.scene['axis_visualization']='X=red, Y=green, Z=blue; helper geometry for inspection only'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

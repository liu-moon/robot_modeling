import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
base=bpy.data.objects.get('base_link.001') or bpy.data.objects.get('base_link')
if base:
 colors={'X':(1,0,0,1),'Y':(0,1,0,1),'Z':(0,0,1,1)}
 for a,c in colors.items():
  mat=bpy.data.materials.get('axis_'+a) or bpy.data.materials.new('axis_'+a); mat.diffuse_color=c
  v={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[a]
  bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.012,depth=.8,location=Vector(v)*.4)
  s=bpy.context.object; s.name='axis_base_link_'+a+'_shaft'; s.parent=base; s.location=Vector(v)*.4; s.data.materials.append(mat); s.rotation_mode='QUATERNION'; s.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(v))
  bpy.ops.mesh.primitive_cone_add(vertices=12,radius1=.035,depth=.1,location=Vector(v)*.85)
  t=bpy.context.object; t.name='axis_base_link_'+a+'_tip'; t.parent=base; t.location=Vector(v)*.85; t.data.materials.append(mat); t.rotation_mode='QUATERNION'; t.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(v))
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

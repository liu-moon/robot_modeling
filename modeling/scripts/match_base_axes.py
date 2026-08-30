import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
for a,v in {'X':Vector((1,0,0)),'Y':Vector((0,1,0)),'Z':Vector((0,0,1))}.items():
 s=bpy.data.objects.get('axis_base_link_'+a+'_shaft'); t=bpy.data.objects.get('axis_base_link_'+a+'_tip')
 if s: s.location=v*.11; s.scale=(1,1,.275)
 if t: t.location=v*.25; t.scale=(1,1,.6)
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

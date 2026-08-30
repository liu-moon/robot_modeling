import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
for a in ['X','Y','Z']:
 s=bpy.data.objects.get('axis_base_link_'+a+'_shaft'); t=bpy.data.objects.get('axis_base_link_'+a+'_tip')
 if s: s.scale.x=2.0/3.0; s.scale.y=2.0/3.0
 if t: t.scale.x=0.044/0.07; t.scale.y=0.044/0.07
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

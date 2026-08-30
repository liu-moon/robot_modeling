import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
for o in bpy.data.objects:
 if 'wheel' in o.name: print(o.name, 'parent=', o.parent.name if o.parent else None, 'type=',o.type)

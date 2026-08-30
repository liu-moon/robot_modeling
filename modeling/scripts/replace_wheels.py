import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
# Remove all original Cybertruck wheel meshes and related wheel cylinders
for o in list(bpy.data.objects):
    if o.name.startswith('Cylinder'):
        bpy.data.objects.remove(o, do_unlink=True)
# Resize imported Mecanum wheel assemblies to match original wheel diameter (~0.99 m)
for o in bpy.data.objects:
    if '_wheel_' in o.name and o.type == 'MESH':
        o.scale = (10.0, 10.0, 10.0)
# Ensure wheel roots are at the Cybertruck axle centers and clearly named
locations={'front_left_wheel_link':(1.807,0.903,-0.457),'front_right_wheel_link':(1.807,-0.91,-0.457),'rear_left_wheel_link':(-2.01,0.903,-0.457),'rear_right_wheel_link':(-2.01,-0.91,-0.457)}
for n,loc in locations.items():
    if n in bpy.data.objects: bpy.data.objects[n].location=loc
bpy.context.scene['wheel_size_m']=0.99
bpy.context.scene['original_wheels_removed']=True
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

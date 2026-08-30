import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
root=bpy.data.objects.get('front_right_wheel_link.001')
if root:
    root.name='front_right_wheel_link'
    joint=bpy.data.objects.get('front_right_wheel_joint.001')
    if joint: joint.name='front_right_wheel_joint'
    meshes=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==root]
    if len(meshes)>1:
        bpy.ops.object.select_all(action='DESELECT')
        for o in meshes:o.select_set(True)
        bpy.context.view_layer.objects.active=meshes[0]
        bpy.ops.object.join()
    if meshes: meshes[0].name='front_right_wheel_visual'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

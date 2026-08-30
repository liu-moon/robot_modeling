import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
for link_name in ['front_left_wheel_link','front_right_wheel_link','rear_left_wheel_link','rear_right_wheel_link']:
    root=bpy.data.objects.get(link_name)
    meshes=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==root]
    if len(meshes)>1:
        bpy.ops.object.select_all(action='DESELECT')
        for o in meshes: o.select_set(True)
        bpy.context.view_layer.objects.active=meshes[0]
        bpy.ops.object.join()
        meshes[0].name=link_name.replace('_link','_visual')
        meshes[0].parent=root
bpy.context.scene['wheel_visuals_combined']=True
bpy.context.scene['ros2_note']='Each wheel has one visual mesh, while wheel links and joints remain separate.'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

import bpy
bpy.ops.wm.open_mainfile(filepath='mecanum_cybercart.blend')
# Join all Cybertruck body visual pieces into one mesh, preserving material slots.
body=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('cart_body_')]
if body:
    bpy.ops.object.select_all(action='DESELECT')
    for o in body: o.select_set(True)
    bpy.context.view_layer.objects.active=body[0]
    bpy.ops.object.join()
    body[0].name='cart_body_visual'
    body[0].parent=None
# Make base_link the root and keep wheel assemblies separate.
base=bpy.data.objects.get('base_link')
if base:
    base.location=(0,0,0)
    base.empty_display_type='CUBE'
    base.empty_display_size=.25
# Ensure wheel roots remain separate links and joints remain distinct.
for n in ['front_left_wheel_link','front_right_wheel_link','rear_left_wheel_link','rear_right_wheel_link']:
    o=bpy.data.objects.get(n)
    if o: o.parent=None
bpy.context.scene['body_visual_combined']=True
bpy.context.scene['ros2_note']='Use cart_body_visual for visual; keep separate simplified collision geometry in URDF.'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

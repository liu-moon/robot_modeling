import bpy, math
from mathutils import Vector
# start from Cybertruck
bpy.ops.wm.open_mainfile(filepath='Cybertruck.blend')
# remove non-model scene helpers
for o in list(bpy.data.objects):
    if o.type in {'CAMERA','LIGHT'} or o.name.startswith('Plane'):
        bpy.data.objects.remove(o, do_unlink=True)
# rename body collection-ish objects
for o in bpy.data.objects:
    if o.type == 'MESH': o.name = 'cart_body_' + o.name
# append RoboMaster wheel meshes
wheel_names=['front_right_wheel_link_visual_0','front_right_wheel_link_visual_1']
with bpy.data.libraries.load('robomaster_ep.blend', link=False) as (data_from,data_to):
    data_to.objects=[n for n in wheel_names if n in data_from.objects]
base=[o for o in data_to.objects if o]
# source dimensions are ~0.1m; scale to Cybertruck wheel size ~1m
positions=[('front_left',1.807,0.903),('front_right',1.807,-0.91),('rear_left',-2.01,0.903),('rear_right',-2.01,-0.91)]
for side,x,y in positions:
    root=bpy.data.objects.new(side+'_wheel_link',None); bpy.context.collection.objects.link(root)
    root.location=(x,y,-0.457)
    joint=bpy.data.objects.new(side+'_wheel_joint',None); bpy.context.collection.objects.link(joint); joint.parent=root
    joint.empty_display_type='ARROWS'; joint.empty_display_size=.18
    for src in base:
        c=src.copy(); c.data=src.data.copy(); bpy.context.collection.objects.link(c); c.name=side+'_wheel_'+src.name.split('_')[-1]; c.parent=root; c.location=(0,0,0); c.scale=(5.0,5.0,5.0)
# coordinate convention: x forward, y left, z up; base_link at ground projection
base_link=bpy.data.objects.new('base_link',None); bpy.context.collection.objects.link(base_link); base_link.empty_display_type='CUBE'; base_link.empty_display_size=.25; base_link.location=(0,0,0)
# Keep visual body independent but tag all body meshes under base_link
for o in bpy.data.objects:
    if o.type=='MESH' and o.name.startswith('cart_body_'): o.parent=base_link
# units and metadata
bpy.context.scene.unit_settings.system='METRIC'; bpy.context.scene.unit_settings.scale_length=1.0
bpy.context.scene['ros2_coordinate_convention']='REP-103: x forward, y left, z up'
bpy.context.scene['wheel_joint_axes']='wheel rotation about y; mecanum rollers omitted from collision'
bpy.ops.wm.save_as_mainfile(filepath='mecanum_cybercart.blend')

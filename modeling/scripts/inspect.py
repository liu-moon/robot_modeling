import bpy
for p in bpy.data.objects:
 print(p.name, p.type, tuple(round(x,3) for x in p.dimensions), tuple(round(x,3) for x in p.location))

import bpy
import os
import re

# ====== CHANGE THIS ======
base_export_path = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\April\fwapril"

# Natural sorting
def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split('([0-9]+)', s)]

# Get all objects recursively
def get_all_objects(collection):
    objs = []
    objs.extend(collection.objects)
    for child in collection.children:
        objs.extend(get_all_objects(child))
    return objs

# Get page collections
page_collections = [col for col in bpy.data.collections if col.name.lower().startswith("page")]
page_collections.sort(key=lambda c: natural_sort_key(c.name))


for col in page_collections:
    
    print(f"\nProcessing: {col.name}")
    
    # Create folders
    page_folder = os.path.join(base_export_path, col.name)
    stl_folder = os.path.join(page_folder, "STL")
    threemf_folder = os.path.join(page_folder, "3MF")
    
    os.makedirs(stl_folder, exist_ok=True)
    os.makedirs(threemf_folder, exist_ok=True)

    # Get objects
    objects = get_all_objects(col)
    objects = sorted(objects, key=lambda o: natural_sort_key(o.name))

    for obj in objects:
        
        if obj.type not in ['MESH', 'CURVE']:
            continue
        
        print(f"  Exporting: {obj.name}")

        # ---------------- DUPLICATE ----------------
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.duplicate()
        temp = bpy.context.active_object

        # Convert to mesh (needed for STL + 3MF)
        if temp.type == 'CURVE':
            bpy.ops.object.convert(target='MESH')

        # Ensure material for 3MF color
        if not temp.data.materials:
            mat = bpy.data.materials.new(name="AutoMaterial")
            mat.use_nodes = True
            temp.data.materials.append(mat)

        # ---------------- STL EXPORT ----------------
        stl_path = os.path.join(stl_folder, obj.name + ".stl")

        bpy.ops.object.select_all(action='DESELECT')
        temp.select_set(True)
        bpy.context.view_layer.objects.active = temp

        bpy.ops.export_mesh.stl(
            filepath=stl_path,
            use_selection=True
        )

        print("    STL done")

        # ---------------- 3MF EXPORT ----------------
        threemf_path = os.path.join(threemf_folder, obj.name + ".3mf")

        bpy.ops.export_mesh.threemf(
            filepath=threemf_path,
            use_selection=True,
            coordinate_precision=8,
            use_mesh_modifiers=True
        )

        print("    3MF done")

        # Cleanup
        bpy.ops.object.delete()
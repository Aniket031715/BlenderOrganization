import bpy

def set_origin_to_top(collection_name):
    collection = bpy.data.collections.get(collection_name)
    
    if not collection:
        print(f"Collection '{collection_name}' not found!")
        return

    for obj in collection.objects:
        if obj.type != 'MESH':
            continue

        # Deselect all first
        bpy.ops.object.select_all(action='DESELECT')

        highest_z = float('-inf')
        highest_point = None

        for vertex in obj.data.vertices:
            world_pos = obj.matrix_world @ vertex.co
            if world_pos.z > highest_z:
                highest_z = world_pos.z
                highest_point = world_pos.copy()

        if highest_point:
            # Move 3D cursor to topmost point of THIS object
            bpy.context.scene.cursor.location = highest_point
            # Make THIS object active
            bpy.context.view_layer.objects.active = obj
            obj.select_set(True)
            # Set origin to cursor
            bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
            print(f"'{obj.name}' origin set to its own top point: {highest_point}")

    print("All done!")

# ---- YOUR COLLECTION NAME HERE ----
set_origin_to_top("IMPORTED_3MF")
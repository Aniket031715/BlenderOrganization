import bpy

def get_all_objects_in_collection(collection):
    """Recursively get all objects from a collection and its subcollections"""
    objects = list(collection.objects)  # Objects directly in this collection
    
    for subcollection in collection.children:  # Go into subcollections
        objects.extend(get_all_objects_in_collection(subcollection))
    
    return objects

def offset_animations_by_scene_order(collection_name):
    # Find the collection by name
    collection = bpy.data.collections.get(collection_name)
    
    if not collection:
        print(f"Collection '{collection_name}' not found!")
        return
    
    # Get all objects from the collection and its subcollections
    all_objects = get_all_objects_in_collection(collection)
    
    counter = 0

    for obj in all_objects:
        if obj.animation_data and obj.animation_data.action:
            action = obj.animation_data.action
            offset = counter

            if offset != 0:
                for slot in action.slots:
                    for layer in action.layers:
                        for strip in layer.strips:
                            if hasattr(strip, 'channelbags'):
                                for channelbag in strip.channelbags:
                                    for fcurve in channelbag.fcurves:
                                        for keyframe in fcurve.keyframe_points:
                                            keyframe.co.x += offset
                                            keyframe.handle_left.x += offset
                                            keyframe.handle_right.x += offset
                                        fcurve.update()

            print(f"Object: '{obj.name}' | Counter: {counter} | Offset: {offset} frame(s)")
            counter += 1

    print(f"\nDone! Processed {counter} animated object(s).")

# ---- GIVE YOUR COLLECTION NAME HERE ----
offset_animations_by_scene_order("IMPORTED_3MF")
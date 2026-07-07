import bpy
import os
import re

# ====== CHANGE THESE ======
base_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\April\fwapril"
parent_collection_name = "IMPORTED_3MF"

# Natural sorting (page1, page2, page10 correct)
def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split('([0-9]+)', s)]

# Get or create parent collection
if parent_collection_name in bpy.data.collections:
    parent_col = bpy.data.collections[parent_collection_name]
else:
    parent_col = bpy.data.collections.new(parent_collection_name)
    bpy.context.scene.collection.children.link(parent_col)

# Get page folders
page_folders = [f for f in os.listdir(base_folder) if f.lower().startswith("page")]
page_folders.sort(key=natural_sort_key)

for page in page_folders:
    
    print(f"\nProcessing: {page}")
    
    page_path = os.path.join(base_folder, page)
    threemf_path = os.path.join(page_path, "3MF")

    if not os.path.exists(threemf_path):
        print("  No 3MF folder found, skipping")
        continue

    # Create page collection
    page_col = bpy.data.collections.new(page)
    parent_col.children.link(page_col)

    # Get 3MF files
    files = [f for f in os.listdir(threemf_path) if f.lower().endswith(".3mf")]
    files.sort(key=natural_sort_key)

    for file in files:
        
        file_path = os.path.join(threemf_path, file)
        print(f"  Importing: {file}")

        # Deselect all
        bpy.ops.object.select_all(action='DESELECT')

        # Import 3MF
        bpy.ops.import_mesh.threemf(filepath=file_path)

        # Get imported objects
        imported_objs = bpy.context.selected_objects

        # Clean name from file
        clean_name = os.path.splitext(file)[0]

        for i, obj in enumerate(imported_objs):
            
            # Rename properly
            if len(imported_objs) > 1:
                obj.name = f"{clean_name}_{i+1}"
            else:
                obj.name = clean_name

            # Remove from all existing collections
            for c in obj.users_collection:
                c.objects.unlink(obj)

            # Add to correct page collection
            page_col.objects.link(obj)
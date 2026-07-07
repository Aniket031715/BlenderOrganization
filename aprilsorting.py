import os
import shutil
import re

# ===== EDIT THESE =====
main_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\April\fwapril"
output_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\NewStoringSystem\April\samaha design"

prefix = "3DP-EAR"
version = "V1"
start_number = 1
# =====================


# 🔥 NATURAL SORT (FIXES ORDER ISSUE)
def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split('([0-9]+)', s)]


# 🔍 FIND FOLDER BY NAME
def find_folder(base, keyword):
    for f in os.listdir(base):
        if keyword.lower() in f.lower():
            return os.path.join(base, f)
    return None


# 🔥 GET GLOBAL IMAGE FOLDER
render_folder = find_folder(main_folder, "render")

if not render_folder:
    raise Exception("❌ Rendered Images folder not found!")

all_images = sorted(os.listdir(render_folder), key=natural_sort_key)

image_index = 0
counter = start_number


print("\n=== STARTING PROCESS ===")

# 🔁 LOOP THROUGH PAGES (CORRECT ORDER)
for page in sorted(os.listdir(main_folder), key=natural_sort_key):

    page_path = os.path.join(main_folder, page)

    if not os.path.isdir(page_path):
        continue

    # Skip render folder
    if "render" in page.lower():
        continue

    print(f"\n📄 Page: {page}")

    output_page_path = os.path.join(output_folder, page)
    os.makedirs(output_page_path, exist_ok=True)

    # 🔍 FIND STL + 3MF
    path_stl = find_folder(page_path, "stl")
    path_3mf = find_folder(page_path, "3mf")

    files_stl = sorted(os.listdir(path_stl), key=natural_sort_key) if path_stl else []
    files_3mf = sorted(os.listdir(path_3mf), key=natural_sort_key) if path_3mf else []

    if not files_stl:
        print("   ⚠️ No STL files found")
        continue

    # 🔁 LOOP ITEMS (BASED ON STL COUNT)
    for i in range(len(files_stl)):

        number = f"{counter:04d}"
        folder_name = f"{prefix}-{number}-{version}"
        new_folder = os.path.join(output_page_path, folder_name)
        os.makedirs(new_folder, exist_ok=True)

        new_name = f"{prefix}-{number}-{version}"

        # -------- STL --------
        fs = files_stl[i]
        ext = os.path.splitext(fs)[1]
        shutil.copy2(
            os.path.join(path_stl, fs),
            os.path.join(new_folder, new_name + ext)
        )

        # -------- 3MF --------
        if i < len(files_3mf):
            f3 = files_3mf[i]
            ext = os.path.splitext(f3)[1]
            shutil.copy2(
                os.path.join(path_3mf, f3),
                os.path.join(new_folder, new_name + ext)
            )

        # -------- IMAGE (GLOBAL, SEQUENTIAL) --------
        if image_index < len(all_images):
            fr = all_images[image_index]
            ext = os.path.splitext(fr)[1]
            shutil.copy2(
                os.path.join(render_folder, fr),
                os.path.join(new_folder, new_name + ext)
            )
            image_index += 1
        else:
            print("   ⚠️ Not enough images!")

        print(f"   ✔ Created: {folder_name}")

        counter += 1


print("\n✅ DONE — Everything perfectly ordered and named")
import os
import shutil

# ===== EDIT THESE =====
main_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\May\IndahCrafter(12-05-2026)\FW"
output_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\NewStoringSystem\May\IndahCrafter(12-05-2026)"

prefix = "3DP-EAR"
version = "V1"

start_number = 316   # 🔥 YOU CONTROL THIS

def find_folder(base, keyword):
    for f in os.listdir(base):
        if keyword.lower() in f.lower():
            return os.path.join(base, f)
    return None

counter = start_number

# Loop through FW / finished folders
for fw_folder in sorted(os.listdir(main_folder)):
    fw_path = os.path.join(main_folder, fw_folder)

    if not os.path.isdir(fw_path):
        continue

    print(f"\n📂 Processing: {fw_folder}")

    # 👉 CREATE DATE FOLDER IN OUTPUT
    output_fw_path = os.path.join(output_folder, fw_folder)
    os.makedirs(output_fw_path, exist_ok=True)

    # Loop through pages
    for page in sorted(os.listdir(fw_path)):
        page_path = os.path.join(fw_path, page)

        if not os.path.isdir(page_path):
            continue

        print(f"   📄 Page: {page}")

        # 👉 CREATE PAGE FOLDER IN OUTPUT
        output_page_path = os.path.join(output_fw_path, page)
        os.makedirs(output_page_path, exist_ok=True)

        path_3mf = find_folder(page_path, "3mf")
        path_stl = find_folder(page_path, "stl")
        path_render = find_folder(page_path, "render")

        files_3mf = sorted(os.listdir(path_3mf)) if path_3mf else []
        files_stl = sorted(os.listdir(path_stl)) if path_stl else []
        files_render = sorted(os.listdir(path_render)) if path_render else []

        max_len = max(len(files_3mf), len(files_stl), len(files_render))

        if max_len == 0:
            print("   ⚠️ Empty page")
            continue

        for i in range(max_len):
            number = f"{counter:04d}"

            folder_name = f"{prefix}-{number}-{version}"
            new_folder = os.path.join(output_page_path, folder_name)
            os.makedirs(new_folder, exist_ok=True)

            new_name = f"{prefix}-{number}-{version}"

            f3 = files_3mf[i] if i < len(files_3mf) else None
            fs = files_stl[i] if i < len(files_stl) else None
            fr = files_render[i] if i < len(files_render) else None

            if f3:
                ext = os.path.splitext(f3)[1]
                shutil.copy2(os.path.join(path_3mf, f3), os.path.join(new_folder, new_name + ext))

            if fs:
                ext = os.path.splitext(fs)[1]
                shutil.copy2(os.path.join(path_stl, fs), os.path.join(new_folder, new_name + ext))

            if fr:
                ext = os.path.splitext(fr)[1]
                shutil.copy2(os.path.join(path_render, fr), os.path.join(new_folder, new_name + ext))

            counter += 1

print("\n✅ DONE — Structure preserved correctly")
import os
import shutil

# ===== EDIT THESE =====
source_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\march\AlphabaticalEarrings\13-02-2026\Yellow"
output_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\NewStoringSystem\March\AlphabaticalEarrings\13-02-2026\Yellow"

prefix = "3DP-EAR"
version = "V1"

start_number = 290   # 🔥 CHANGE THIS (e.g., 1200, 500, etc.)

# =====================

# Find folders
def find_folder(base, keyword):
    for f in os.listdir(base):
        if keyword.lower() in f.lower():
            return os.path.join(base, f)
    return None

path_3mf = find_folder(source_folder, "3mf")
path_stl = find_folder(source_folder, "stl")
path_render = find_folder(source_folder, "render")

if not (path_3mf and path_stl and path_render):
    print("❌ Missing required folders (3MF / STL / Render)")
    exit()

files_3mf = sorted(os.listdir(path_3mf))
files_stl = sorted(os.listdir(path_stl))
files_render = sorted(os.listdir(path_render))

min_len = min(len(files_3mf), len(files_stl), len(files_render))

print(f"Found {min_len} models")

counter = start_number

for i in range(min_len):
    number = f"{counter:04d}"

    folder_name = f"{prefix}-{number}-{version}"
    new_folder = os.path.join(output_folder, folder_name)
    os.makedirs(new_folder, exist_ok=True)

    new_name = f"{prefix}-{number}-{version}"

    f3 = files_3mf[i]
    fs = files_stl[i]
    fr = files_render[i]

    ext3 = os.path.splitext(f3)[1]
    exts = os.path.splitext(fs)[1]
    extr = os.path.splitext(fr)[1]

    shutil.copy2(os.path.join(path_3mf, f3), os.path.join(new_folder, new_name + ext3))
    shutil.copy2(os.path.join(path_stl, fs), os.path.join(new_folder, new_name + exts))
    shutil.copy2(os.path.join(path_render, fr), os.path.join(new_folder, new_name + extr))

    counter += 1

print("✅ DONE")
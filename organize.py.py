import os
import shutil

# ===== PATHS =====
february_path = r"C:\Users\anike\Documents\3D_printing\1Earrings\february"
output_base = r"C:\Users\anike\Documents\3D_printing\1Earrings\NewStoringSystem"

prefix = "3DP-EAR"
version = "V1"

counter = 1

# Proper date sorting
def sort_dates(folder_name):
    try:
        d, m, y = folder_name.split("-")
        return int(y), int(m), int(d)
    except:
        return (9999, 99, 99)

# Find folder by multiple keywords
def find_finished_folder(base):
    for f in os.listdir(base):
        name = f.lower()
        if "finished" in name or name.strip() == "fw" or "fw" in name:
            return os.path.join(base, f)
    return None

def find_folder(base, keyword):
    for f in os.listdir(base):
        if keyword.lower() in f.lower():
            return os.path.join(base, f)
    return None

date_folders = sorted(os.listdir(february_path), key=sort_dates)

for date in date_folders:
    date_path = os.path.join(february_path, date)

    if not os.path.isdir(date_path):
        continue

    print(f"\n🔍 Processing: {date}")

    # 👇 FIXED HERE
    finished_path = find_finished_folder(date_path)

    if not finished_path:
        print(f"❌ ERROR: No 'finished' or 'FW' folder in {date}")
        continue

    path_3mf = find_folder(finished_path, "3mf")
    path_stl = find_folder(finished_path, "stl")
    path_render = find_folder(finished_path, "render")

    if not path_3mf:
        print(f"❌ ERROR: 3MF folder missing in {date}")
        continue
    if not path_stl:
        print(f"❌ ERROR: STL folder missing in {date}")
        continue
    if not path_render:
        print(f"❌ ERROR: Render folder missing in {date}")
        continue

    files_3mf = sorted(os.listdir(path_3mf))
    files_stl = sorted(os.listdir(path_stl))
    files_render = sorted(os.listdir(path_render))

    print(f"   Files → 3MF:{len(files_3mf)} STL:{len(files_stl)} RENDER:{len(files_render)}")

    min_len = min(len(files_3mf), len(files_stl), len(files_render))

    if min_len == 0:
        print(f"⚠️ WARNING: Empty folder in {date}")
        continue

    output_date_folder = os.path.join(output_base, date)
    os.makedirs(output_date_folder, exist_ok=True)

    for i in range(min_len):
        number = f"{counter:04d}"

        folder_name = f"{prefix}-{number}-{version}"
        new_folder = os.path.join(output_date_folder, folder_name)
        os.makedirs(new_folder, exist_ok=True)

        new_name = f"{prefix}-{number}-{version}"

        f3 = files_3mf[i]
        fs = files_stl[i]
        fr = files_render[i]

        ext3 = os.path.splitext(f3)[1]
        exts = os.path.splitext(fs)[1]
        extr = os.path.splitext(fr)[1]

        try:
            shutil.copy2(os.path.join(path_3mf, f3), os.path.join(new_folder, new_name + ext3))
            shutil.copy2(os.path.join(path_stl, fs), os.path.join(new_folder, new_name + exts))
            shutil.copy2(os.path.join(path_render, fr), os.path.join(new_folder, new_name + extr))
        except Exception as e:
            print(f"❌ ERROR copying in {date}: {e}")
            continue

        counter += 1

print("\n✅ DONE — Everything processed successfully")
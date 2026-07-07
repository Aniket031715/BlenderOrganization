import os
import shutil

# =====================================================
# INPUT / OUTPUT
# =====================================================

main_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\May\DesignByJulimar\FW"

output_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\NewStoringSystem\May\DesignByJulimar"

prefix = "3DP-EAR"
version = "V1"

start_number = 2421

counter = start_number


# =====================================================
# SMART NUMERIC SORT
# =====================================================

def numeric_sort(files):

    def extract_number(filepath):

        filename = os.path.basename(filepath)

        name = os.path.splitext(filename)[0]

        digits = ''.join(filter(str.isdigit, name))

        if digits:
            return int(digits)

        return 999999

    return sorted(files, key=extract_number)


# =====================================================
# SMART FOLDER FINDER
# =====================================================

def find_folder(base, keywords):

    for f in os.listdir(base):

        full_path = os.path.join(base, f)

        if not os.path.isdir(full_path):
            continue

        folder_name = f.lower().replace(" ", "")

        for keyword in keywords:

            keyword = keyword.lower().replace(" ", "")

            if keyword in folder_name:
                return full_path

    return None


# =====================================================
# START
# =====================================================

for page in sorted(os.listdir(main_folder)):

    page_path = os.path.join(main_folder, page)

    if not os.path.isdir(page_path):
        continue

    print("\n=====================================")
    print(f"📄 PROCESSING PAGE: {page}")
    print("=====================================")

    # =================================================
    # CREATE PAGE OUTPUT
    # =================================================

    output_page_path = os.path.join(
        output_folder,
        page
    )

    os.makedirs(output_page_path, exist_ok=True)

    # =================================================
    # FIND FOLDERS
    # =================================================

    path_3mf = find_folder(page_path, [
        "3mf"
    ])

    path_stl = find_folder(page_path, [
        "stl"
    ])

    path_render = find_folder(page_path, [
        "render",
        "renders",
        "rendered",
        "renderedimages",
        "images",
        "preview"
    ])

    print("3MF Folder   :", path_3mf)
    print("STL Folder   :", path_stl)
    print("Render Folder:", path_render)

    # =================================================
    # GET FILES
    # =================================================

    files_3mf = []
    files_stl = []
    files_render = []

    # =================================================
    # GET 3MF FILES
    # =================================================

    if path_3mf:

        for root, dirs, files in os.walk(path_3mf):

            for f in files:

                if f.lower().endswith(".3mf"):

                    files_3mf.append(
                        os.path.join(root, f)
                    )

        files_3mf = numeric_sort(files_3mf)

    # =================================================
    # GET STL FILES
    # =================================================

    if path_stl:

        for root, dirs, files in os.walk(path_stl):

            for f in files:

                if f.lower().endswith(".stl"):

                    files_stl.append(
                        os.path.join(root, f)
                    )

        files_stl = numeric_sort(files_stl)

    # =================================================
    # GET RENDER FILES
    # =================================================

    if path_render:

        for root, dirs, files in os.walk(path_render):

            for f in files:

                if f.lower().endswith((
                    ".png",
                    ".jpg",
                    ".jpeg",
                    ".webp"
                )):

                    files_render.append(
                        os.path.join(root, f)
                    )

        files_render = numeric_sort(files_render)

    # =================================================
    # DEBUG
    # =================================================

    print(f"3MF Files   : {len(files_3mf)}")
    print(f"STL Files   : {len(files_stl)}")
    print(f"Render Files: {len(files_render)}")

    # =================================================
    # TOTAL PRODUCTS
    # =================================================

    max_len = max(
        len(files_3mf),
        len(files_stl),
        len(files_render)
    )

    if max_len == 0:

        print("⚠️ No files found")

        continue

    # =================================================
    # CREATE PRODUCT FOLDERS
    # =================================================

    for i in range(max_len):

        number = f"{counter:04d}"

        folder_name = f"{prefix}-{number}-{version}"

        new_folder = os.path.join(
            output_page_path,
            folder_name
        )

        os.makedirs(new_folder, exist_ok=True)

        new_name = f"{prefix}-{number}-{version}"

        print(f"\n✅ Creating {folder_name}")

        # =============================================
        # COPY 3MF
        # =============================================

        if i < len(files_3mf):

            f3 = files_3mf[i]

            ext = os.path.splitext(f3)[1]

            destination = os.path.join(
                new_folder,
                new_name + ext
            )

            shutil.copy2(f3, destination)

            print("   ✔ 3MF Copied")

        # =============================================
        # COPY STL
        # =============================================

        if i < len(files_stl):

            fs = files_stl[i]

            ext = os.path.splitext(fs)[1]

            destination = os.path.join(
                new_folder,
                new_name + ext
            )

            shutil.copy2(fs, destination)

            print("   ✔ STL Copied")

        # =============================================
        # COPY RENDER
        # =============================================

        if i < len(files_render):

            fr = files_render[i]

            ext = os.path.splitext(fr)[1]

            destination = os.path.join(
                new_folder,
                new_name + ext
            )

            shutil.copy2(fr, destination)

            print("   ✔ Render Copied")

        counter += 1


# =====================================================
# DONE
# =====================================================

print("\n=====================================")
print("✅ DONE — Everything copied successfully")
print("=====================================")
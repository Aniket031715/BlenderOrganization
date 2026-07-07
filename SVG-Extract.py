import os
import zipfile
import shutil

# ====== CHANGE THESE PATHS ======

source_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\May\Nightsun(15-05-2026)\page3\Downloaded"

target_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\May\Nightsun(15-05-2026)\page3\Extracted"

# ============================================
# CREATE TARGET FOLDER
# ============================================

os.makedirs(target_folder, exist_ok=True)

# ============================================
# GET FILES
# ============================================

files = sorted(os.listdir(source_folder))

# ============================================
# COUNTER
# ============================================

counter = 1

# ============================================
# LOOP FILES
# ============================================

for file_name in files:

    file_path = os.path.join(source_folder, file_name)

    # ========================================
    # CASE 1: NORMAL SVG
    # ========================================

    if file_name.lower().endswith(".svg"):

        print(f"Copying SVG: {file_name}")

        ext = os.path.splitext(file_name)[1]

        new_name = f"SVG_{counter:04d}{ext}"

        destination = os.path.join(
            target_folder,
            new_name
        )

        shutil.copy2(file_path, destination)

        counter += 1

    # ========================================
    # CASE 2: ZIP FILE
    # ========================================

    elif file_name.lower().endswith(".zip"):

        print(f"Checking ZIP: {file_name}")

        try:

            with zipfile.ZipFile(file_path, 'r') as zip_ref:

                found_svg = False

                # ====================================
                # SEARCH ALL FILES INSIDE ZIP
                # ====================================

                for zip_file in zip_ref.namelist():

                    if zip_file.lower().endswith(".svg"):

                        print(f"  Found SVG inside ZIP: {zip_file}")

                        # ==============================
                        # EXTRACT TEMP
                        # ==============================

                        zip_ref.extract(
                            zip_file,
                            target_folder
                        )

                        extracted_path = os.path.join(
                            target_folder,
                            zip_file
                        )

                        # ==============================
                        # CREATE UNIQUE NAME
                        # ==============================

                        ext = os.path.splitext(zip_file)[1]

                        new_name = f"SVG_{counter:04d}{ext}"

                        final_path = os.path.join(
                            target_folder,
                            new_name
                        )

                        # ==============================
                        # MOVE TO ROOT
                        # ==============================

                        shutil.move(
                            extracted_path,
                            final_path
                        )

                        # ==============================
                        # REMOVE EMPTY FOLDERS
                        # ==============================

                        try:
                            os.removedirs(
                                os.path.dirname(
                                    extracted_path
                                )
                            )
                        except:
                            pass

                        counter += 1

                        found_svg = True

                        break

                if not found_svg:
                    print("  ⚠️ No SVG found inside ZIP")

        except Exception as e:

            print(f"  ❌ ERROR: {e}")

# ============================================
# DONE
# ============================================

print("\n===================================")
print("✅ DONE")
print(f"✅ Total SVGs Extracted: {counter - 1}")
print("===================================")
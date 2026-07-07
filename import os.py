import os
import zipfile
import shutil

# ====== CHANGE THESE PATHS ======
source_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\May\AquaArtistryCreations(10-05-2026)\Downloaded"
target_folder = r"C:\Users\anike\Documents\3D_printing\1Earrings\regular\May\AquaArtistryCreations(10-05-2026)\Extracted"

# Create target folder if it doesn't exist
os.makedirs(target_folder, exist_ok=True)

# Get files in sorted order
files = sorted(os.listdir(source_folder))

for file_name in files:
    file_path = os.path.join(source_folder, file_name)

    # ---- CASE 1: SVG file ----
    if file_name.lower().endswith(".svg"):
        print(f"Copying SVG: {file_name}")
        shutil.copy(file_path, target_folder)

    # ---- CASE 2: ZIP file ----
    elif file_name.lower().endswith(".zip"):
        print(f"Checking ZIP: {file_name}")

        with zipfile.ZipFile(file_path, 'r') as zip_ref:
            # Loop through all files inside zip (including subfolders)
            for zip_file in zip_ref.namelist():
                if zip_file.lower().endswith(".svg"):
                    print(f"  Found SVG inside ZIP: {zip_file}")

                    # Extract only that SVG
                    zip_ref.extract(zip_file, target_folder)

                    # Optional: Rename/move to root of target folder
                    extracted_path = os.path.join(target_folder, zip_file)
                    final_path = os.path.join(target_folder, os.path.basename(zip_file))

                    # Move to main target folder if inside subfolder
                    if extracted_path != final_path:
                        shutil.move(extracted_path, final_path)

                        # Remove empty folders created during extraction
                        try:
                            os.removedirs(os.path.dirname(extracted_path))
                        except:
                            pass

                    break  # Stop after first SVG found
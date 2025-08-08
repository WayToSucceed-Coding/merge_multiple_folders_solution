import os
import shutil

source_folders = ["FolderA", "FolderB", "FolderC"]
target_folder = "Merged_Folder"

# Create target folder
os.makedirs(target_folder, exist_ok=True)

# Loop through each source folder
for folder in source_folders:
    for file_name in os.listdir(folder):
        source_path = os.path.join(folder, file_name)

        if not os.path.isdir(source_path):
    
            dest_path = os.path.join(target_folder, file_name)
            shutil.move(source_path, dest_path)
            print(f"Moved: {file_name}")

print("All files have been merged into:", target_folder)
import os
import shutil

def organize_files(directory_path):
    """
    A simple developer utility to automatically organize files 
    into folders based on their extensions.
    """
    if not os.path.exists(directory_path):
        print("Directory does not exist.")
        return

    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        
        if os.path.isdir(file_path):
            continue

        file_extension = filename.split('.')[-1].lower()
        if len(filename.split('.')) == 1:
            file_extension = "others"

        target_folder = os.path.join(directory_path, f"{file_extension}_files")
        
        if not os.path.exists(target_folder):
            os.makedirs(target_folder)

        shutil.move(file_path, os.path.join(target_folder, filename))
        print(f"Moved: {filename} -> {target_folder}")

if __name__ == "__main__":
    target_directory = input("Enter the path of the directory to organize: ")
    organize_files(target_directory)
    print("Organization complete!")
  

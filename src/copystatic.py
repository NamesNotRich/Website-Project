import os
import shutil

def copy_directory(source_dir, destination_dir):
    if not os.path.exists(destination_dir):
        os.mkdir(destination_dir)
    for item in os.listdir(source_dir):
        source_path = os.path.join(source_dir, item)
        dest_path = os.path.join(destination_dir, item)
        if os.path.isfile(source_path):
            print(f"{source_path} -> {dest_path}")
            shutil.copy(source_path, dest_path)
        else:
            copy_directory(source_path, dest_path)

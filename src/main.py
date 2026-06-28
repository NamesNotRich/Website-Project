import os
import shutil
import sys

from copystatic import copy_directory
from gencontent import generate_pages_recursive


dir_path_static = "./static"
dir_path_docs = "./docs"
dir_path_content = "./content"
file_path_template = "./template.html"

if len(sys.argv) > 1:
    basepath = sys.argv[1]
else:
    basepath = "/"


def main() -> None:
    print("Deleteing public directory...")
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)

    print("Copying static files to docs directory...")
    copy_directory(dir_path_static, dir_path_docs)

    print("Generating pages...")
    generate_pages_recursive(
        dir_path_content,
        file_path_template,
        dir_path_docs,
        basepath,
        )


main()

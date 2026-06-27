import os
import shutil

from copystatic import copy_directory

def main() -> None:
    if os.path.exists("./public/"):
        shutil.rmtree("./public/")
    return copy_directory("./static/", "./public/")

main()

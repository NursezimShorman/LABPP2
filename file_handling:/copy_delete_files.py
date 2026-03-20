import shutil
import os

shutil.copy("example.txt", "example_copy.txt")

if os.path.exists("example_copy.txt"):
    os.remove("example_copy.txt")
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

if __name__ == "__main__":
    print(get_files_info(".", "."))
    print(get_files_info(".", "pkg"))
    print(get_files_info(".", "/bin"))
    print(get_files_info(".", "../"))
    print(get_file_content(".", "main.py"))
    print(get_file_content(".", "pkg/calculator.py"))
    print(get_file_content(".", "/bin/cat"))
    print(write_file(".", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(write_file(".", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file(".", "/tmp/temp.txt", "this should not be allowed"))
    print(run_python_file(".", "main.py"))
    # print(run_python_file(".", "tests.py"))  # Commented out to prevent infinite recursion
    print(run_python_file(".", "../main.py")) #(this should return an error)
    print(run_python_file(".", "nonexistent.py")) #(this should return an error)

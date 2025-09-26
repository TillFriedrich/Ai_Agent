from functions.run_python_file import run_python_file
from config import MAX_CHARS


print(f"{run_python_file("calculator", "main.py")} \n")


print(f"{run_python_file("calculator", "main.py", ["3 + 5"])} \n")


print(f"{run_python_file("calculator", "tests.py")} \n")

print(f"{run_python_file("calculator", "../main.py")} \n")

print(f"{run_python_file("calculator", "nonexistent.py")} \n")

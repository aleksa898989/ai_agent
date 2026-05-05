from functions.run_python_file import run_python_file

print("=== Run calculator without args ===")
print(run_python_file("calculator", "main.py"))

print()
print("=== Run calculator with '3 + 5' ===")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print()
print("=== Run calculator tests ===")
print(run_python_file("calculator", "tests.py"))

print()
print("=== Try to run ../main.py ===")
print(run_python_file("calculator", "../main.py"))

print()
print("=== Try to run nonexistent.py ===")
print(run_python_file("calculator", "nonexistent.py"))

print()
print("=== Try to run lorem.txt ===")
print(run_python_file("calculator", "lorem.txt"))

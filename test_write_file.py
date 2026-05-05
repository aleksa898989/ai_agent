from functions.write_file import write_file

print("Overwrite lorem.txt:")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print()
print("Write new file pkg/morelorem.txt:")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print()
print("Write outside working directory:")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

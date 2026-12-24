import os

# Get current working directory
# print(os.getcwd())

# Change current working directory
# os.chdir(r"E:\KaushVerse-CS\04_🧑‍💻Programming\01_🐍_Python\45_📚_Libraries\09_📁_os")

# Lists files and directories
# print(os.listdir())

# Create a directory
# os.mkdir("my_folder")

# Create nested directories
# os.makedirs("parent/child/grandchild", exist_ok=True)

# Remove an empty directory
# os.rmdir("my_folder")

# Remove nested empty directories
# os.removedirs("parent/child/grandchild")

# Check whether directory exists
# print(os.path.isdir("my_folder"))

# Get absolute path
# print(os.path.abspath("file.txt"))

"""
File Operations
"""

# Check whether file exists
print(os.path.exists("example.txt"))

# Check whether path is a file
print(os.path.isfile("example.txt"))

# Get file size in bytes
# print(os.path.getsize('example.txt'))

# Get file modification timestamp
# print(os.path.getmtime('example.txt'))

# Get file creation metadata (platform-dependent)
# print(os.path.getctime('example.txt'))

# Rename a file
# os.rename("old.txt", 'new.txt')

# Replace destination file
# os.replace('example.txt', 'new.txt')

# Remove a file
os.remove('new.txt')


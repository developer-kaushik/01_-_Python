from pathlib import Path

# data_path = Path(__file__).parent / "data" # E:\KaushVerse-CS\04_🧑‍💻Programming\01_🐍_Python\45_📚_Libraries\10_🛣️_pathlib\data

# data_path = Path("AeroMind") / "data"  / "raw" # AeroMind\data\raw

project = Path("AeroMind")

print(type(project)) # <class 'pathlib.WindowsPath'>

print("Current Working Directory:", Path.cwd()) # Current Working Directory: E:\KaushVerse-CS\04_🧑‍💻Programming\01_🐍_Python\45_📚_Libraries\10_🛣️_pathlib

print("Home Directory:", Path.home()) # Home Directory: C:\Users\Kaush

data_dir = Path("data")

print("Data Directory:", data_dir) # Data Directory: data

# Relative Path
relative_path = Path("data") / "raw" / "file.txt"

print("Relative Path:", relative_path) # Relative Path: data\raw\file.txt

# Absolute Path
absolute_path = Path.cwd() / "data" / "raw" / "file.txt"

print("Absolute Path:", absolute_path) # Absolute Path: E:\KaushVerse-CS\04_🧑‍💻Programming\01_🐍_Python\45_📚_Libraries\10_🛣️_pathlib\data\raw\file.txt

# Path Joining

root = Path("AeroMind")
data = root / "data"
raw = data / "raw"
training_file = raw / "train.csv"

print("Training File:", training_file) # Training File: AeroMind\data\raw\train.csv

# Alternative way to join paths
training_file_alt = Path("AeroMind", "data", "raw", "train.csv")

print("Training File (Alternative):", training_file_alt) # Training File (Alternative): AeroMind\data\raw\train.csv

#

file = Path("data/raw/train.csv")

print("File with new name:", file.with_name("test.csv")) # data\raw\test.csv

print("File with new suffix:", file.with_suffix(".txt")) # data\raw\train.txt

print("File with new stem:", file.with_stem("test")) # data\raw\test.csv

print("File parent relative to data:", file.parent.relative_to("data")) # raw


# Text file write
file = Path("data/raw/train.txt")

file.parent.mkdir(parents=True, exist_ok=True) # Create the parent directory if it doesn't exist

file.write_text(
    "AeroMind is a leading AI and Data Science company that provides innovative solutions to complex problems. Our team of experts leverages cutting-edge technologies to deliver high-quality services and products to our clients.",
    encoding="utf-8"
)

# Text file read
content = file.read_text(encoding="utf-8")
print("File Content:", content)

# Binary data
binary_file = Path("data/model.bin")
binary_file.write_bytes(b'\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09')

data = binary_file.read_bytes()
print("Binary Data:", data) # Binary Data: b'\x00\x01\x02

# Advanced file handling
file_path = Path("data/raw/train.txt")

with file_path.open("w", encoding="utf-8") as f:
    f.write("This is a sample text file for testing purposes.")
    f.write("\nIt contains multiple lines of text to demonstrate file handling capabilities.")

with file_path.open("r", encoding="utf-8") as f:
    for line in f:
        print("Line:", line.strip())

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()
    print("All Lines:", lines)


with file_path.open('r', encoding="utf-8") as f:
    content = f.read()
    print("File Content Read:", content)
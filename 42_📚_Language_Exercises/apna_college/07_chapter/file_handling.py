from pathlib import Path

file_path = Path("sample.txt")

# r = read
file_path.write_text(
    "Hello\nWorld\nPython",
    encoding="utf-8",
)

f = open(file_path, "r", encoding="utf-8")
data = f.read()
f.close()
print("r  ->", data)


# w = write
f = open(file_path, "w", encoding="utf-8")
f.write("New content")
f.close()

print("w  ->", file_path.read_text(encoding="utf-8"))


# a = append
f = open(file_path, "a", encoding="utf-8")
f.write("\nAppended content")
f.close()

print("a  ->", file_path.read_text(encoding="utf-8"))


# r+ = read + write
f = open(file_path, "r+", encoding="utf-8")
data = f.read()
print("r+ read  ->", data)

f.seek(0)
f.write("Updated")
f.close()

print("r+ final ->", file_path.read_text(encoding="utf-8"))


# w+ = write + read
# Existing content is truncated when the file is opened.
f = open(file_path, "w+", encoding="utf-8")
f.write("w+ content")
f.seek(0)
data = f.read()
f.close()

print("w+ ->", data)


# a+ = append + read
# Opening position is at the end, so seek(0) is used before reading.
f = open(file_path, "a+", encoding="utf-8")
f.write("\na+ appended content")
f.seek(0)
data = f.read()
f.close()

print("a+ ->", data)


# readline() = read one line
f = open(file_path, "r", encoding="utf-8")
line1 = f.readline()
line2 = f.readline()
f.close()

print("readline 1 ->", line1, end="")
print("readline 2 ->", line2, end="")


# write() returns number of characters written
f = open(file_path, "w", encoding="utf-8")
count = f.write("Hello")
f.close()

print("characters written ->", count)


# Best practice: with open(...)
with open(file_path, "r", encoding="utf-8") as f:
    data = f.read()

print("with open ->", data)

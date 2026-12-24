with open("sample.txt", "w") as file:
    file.write("Learning file systems")


with open("sample.txt", "r") as file:
    print(file.read())


with open("sample.txt", "a") as file:
    file.write("\nProcessing another batch")

###########################################################

from pathlib import Path

file_path = Path("sample.txt")

print(file_path.exists())
print(file_path.name)
print(file_path.suffix)

directory = Path("data")

directory.mkdir(exist_ok=True)

print(directory.exists())
print(directory.is_dir())

print(directory.resolve())
print(directory.parent)
print(directory.is_file())

print(Path.cwd())

for item in directory.iterdir():
    print(item)



data_file = directory / "batch.txt"

data_file.write_text("First data batch")

print(data_file.exists())
print(data_file.read_text())


print(data_file.name)
print(data_file.suffix)
print(data_file.stat().st_size)
print(data_file.is_file())

data_file.unlink()
print(data_file.exists())

directory.rmdir()
print(directory.exists())
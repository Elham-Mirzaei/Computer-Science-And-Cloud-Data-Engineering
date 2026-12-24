## Day 40 — File Systems

### 1. File System Fundamentals
- A storage device (SSD/HDD) physically stores data.
- A file system organizes, locates, and manages files and directories on storage.
- Applications decide what data to save; the OS and file system manage its storage and access.

### 2. Files, Directories, and Paths
- A file is a named collection of data with metadata such as name, size, timestamps, and permissions.
- Directories organize files hierarchically.
- Absolute paths start from the root.
- Relative paths are resolved from the current working directory.

### 3. File System Types
- NTFS: commonly used by Windows.
- FAT32/exFAT: commonly used for removable storage.
- ext4: commonly used by Linux.
- APFS: used by Apple operating systems.
- Journaling helps file systems recover consistently after unexpected shutdowns.

### 4. File Operations in Python
- `open(path, "r")`: read.
- `open(path, "w")`: create or overwrite.
- `open(path, "a")`: append or create.
- `open(path, "x")`: create exclusively; fail if the file exists.
- Text mode reads and writes strings; binary mode reads and writes bytes.
- `with open(...)` automatically closes the file.

### 5. pathlib
- `Path("file.txt")`: represents a path.
- `.exists()`: checks whether a path exists.
- `.name` and `.suffix`: retrieve filename and extension.
- `.resolve()`: returns an absolute path.
- `.parent`: returns the parent directory.
- `.cwd()`: returns the current working directory.
- `.mkdir()`: creates a directory.
- `.iterdir()`: iterates over directory contents.
- `.write_text()` / `.read_text()`: write and read text.
- `.stat().st_size`: retrieves file size in bytes.
- `.is_file()` / `.is_dir()`: check path type.
- `.unlink()`: deletes a file.
- `.rmdir()`: deletes an empty directory.

### 6. Data Engineering Applications
- Data lakes commonly use Bronze (raw), Silver (cleaned), and Gold (analytics-ready) layers.
- Partitioning organizes data by values such as year, month, and day.
- Partition pruning avoids reading irrelevant partitions.
- CSV is row-oriented text; JSON supports flexible nested structures.
- Parquet is a binary columnar format that allows analytical engines to read selected columns efficiently.
- The small-files problem occurs when many tiny files create excessive metadata, file-opening, and processing overhead.

### Key Takeaways
- File systems manage how data is organized and accessed on storage.
- Relative paths depend on the working directory.
- `unlink()` deletes files; `rmdir()` deletes empty directories.
- Partitioning and columnar formats can improve analytical query performance.

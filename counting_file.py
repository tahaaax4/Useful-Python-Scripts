from pathlib import Path

src_file = Path(r"")

count = 0

#Basic Loop over Files
for file in src_file.iterdir():
    if file.is_file():
        count += 1
        
#To Check Count
print(f"Total File: {count}")
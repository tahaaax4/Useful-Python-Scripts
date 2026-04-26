from pathlib import Path
import shutil

#Folder File is in
source_location = Path(r'')
#Folder File Move in
move_location = Path(r'')

#Loop through Files
for file in source_location.iterdir():
    if file.suffix in ['.mkv', '.mov', '.mp4']:
        
        #join the path
        new_location = move_location / file.name

        #For Error Handling
        try:
            #Move The Files
            shutil.move(str(file), str(new_location))

        except FileNotFoundError:
            print(f"FILE NOT FOUND {file.name}")

        except Exception as e:
            print(f"File moving Error {file.name}, {e}")    


print("Move Successful")
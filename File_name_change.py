from pathlib import Path


def name_change(source_file):

    #Loop on file, enumerate for how much file
    for i, file in enumerate(source_file.iterdir(), start=1):

        print(f"{i} {file.name}")

        #Get Name
        name = file.stem
        # print(name)

        #Get Extension
        extension = file.suffix
        # print(extension)

        #Make it in List
        splitted = name.split(" ")
        # print(splitted)

        #Choose what you want to name in List Index
        new_name = f"{splitted[0]}-{splitted[1]}-{splitted[2]} {splitted[4]} {splitted[5]}{extension}"
        print(f"{i}: {new_name}")

        #Give new Name
        new_path = file.with_name(new_name)
        # print(new_path)
        print(f"Renaming: {file.name} -> {new_name}")

        file.rename(new_path)

    print("Rename Sucessfull...")

#Give Path to the Folder
path = Path(r"")

name_change(path)

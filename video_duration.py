from pathlib import Path
from moviepy import VideoFileClip

def files_length(folder_path):

    #Need var to store seconds
    total_seconds = 0

    #Loop in files
    for file in folder_path.iterdir():
        if file.is_file(): 
            try:
                # Use this to get Duration
                with VideoFileClip(str(file)) as video:
                    #Add
                    total_seconds += video.duration
                    print(f"{file.name} --> {video.duration/60:.2f}min")
            except Exception as e:
                print(f"Skipping {file.name}: Not a video or error occurred.")

    #Calculations for hr, min, sec
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = int(total_seconds % 60)

    print("-" * 30)
    return f"Total Hours ({hours}hr:{minutes}min:{seconds}sec)"

# Call and Print
path = Path(r"") #give Path to the folder

print(files_length(path))

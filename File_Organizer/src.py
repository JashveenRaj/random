from pathlib import Path

empty_set = set()

folder = Path("C:\\Users\\Jash Progs\\Python\\File_Organizer\\Examplefolder")

for item in folder.iterdir():
    new_pth = Path(str(item.suffix[1:]).capitalize())
    if new_pth not in empty_set:
        new_pth.mkdir(parents=True, exist_ok=True)
        empty_set.add(item.suffix)
        new_pth.replace(item)
    else:
        new_pth.replace(item)

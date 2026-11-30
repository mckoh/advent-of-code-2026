from aocd import get_data
from os.path import exists
from pprint import pprint
from os import environ

def loader(day, verbose=1):
    session = environ["AOC_SESSION"]
    in_data = get_data(day=day, year=2015, session=session)
    file_path = f"day_{day:02d}.data"
    if not exists(file_path):
        print(f"No data file, yet. Create backup file with name {file_path}")
        with open(file_path, "w") as backup_file:
            backup_file.write(in_data)

    if verbose==1:
        print("\nTHIS IS HOW YOUR DATA LOOK LIKE (Only first 5 records are shown):")
        pprint(in_data[:5])

    return in_data
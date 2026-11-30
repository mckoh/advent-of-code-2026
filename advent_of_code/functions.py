from aocd import get_data
from aocd.exceptions import PuzzleLockedError
from os.path import exists, join
from pprint import pprint
from os import environ

def loader(day, year=2026):
    session = environ["AOC_SESSION"]

    try:
        in_data = get_data(day=day, year=year, session=session)
        file_path = join("data", f"day_{day:02d}.data")
        if not exists(file_path):
            print(f"No data file, yet. Create backup file with name {file_path}")
            with open(file_path, "w") as backup_file:
                backup_file.write(in_data)

        print("\nTHIS IS HOW YOUR DATA LOOK LIKE (Only first 5 records are shown):")
        pprint(in_data[:5])

        return in_data

    except PuzzleLockedError:
        print(f"There is no data for day {day}/{year} yet. Try it later.")
import os
from maze_files import load_file
from maze import maze, mazesolver


def choose_file():
    if not os.path.exists("mazes"):  # error handle if theres no mazes folder
        print("mazes folder does not exist!")
        exit()
    files = os.listdir("mazes")  # gives the list of available files
    available = []
    for filename in files:  # simple loop to add all files which end with .txt to the available list
        if filename.endswith(".txt"):
            available.append(filename)
    available.sort()  # sort the list so it goes 1. 2. etc...
    if len(available) == 0:  # error handle for empty folder
        print("no files in the mazes folder")
        exit()
    return available


def asciisolve():
    available = choose_file()
    for i in range(len(available)):
        print(f"{i + 1}. {available[i]}")
    filechoice = input(f"choose a number between 1 and {len(available)}: ")
    if not filechoice.isdigit() or int(filechoice) < 1 or int(filechoice) > len(available):
        print(f"wrong choice, choose a number between 1 and {len(available)} ")
        return
    try:
        coords = load_file(available[int(filechoice) - 1])
        solver = mazesolver(maze(coords))
        path = solver.solve()
    except ValueError as bug:
        print(bug)
        return
    print_maze(coords, path, solver.solved)


def print_maze(coords, path, solved):  # original maze print for ascii
    print("input: ")
    for line in coords:
        print("".join(line))  # prints out the input
    if not path:  # error handle for no path
        print("there is no possible route")
    else:
        print("output: ")
        for line in solved:
            print("".join(line).replace(".", " "))  # prints ready output line by line
        print(f"Route length: {len(path) - 1} steps")  # prints steps

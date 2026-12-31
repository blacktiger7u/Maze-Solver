def load_file(choice):
    with open(f"mazes/{choice}") as file:
        coords = []
        for line in file:
            x = line.rstrip("\n")
            coords.append(list(x))  # split the lines into single signs
        validate(coords)
    return coords


def validate(coords):  # function which solves the path of a maze
    if len(coords) == 0:
        raise ValueError("maze is empty")
    started = False
    ended = False
    allowed = ["S", "E", "#", " "]
    for k in coords:  # error handling for unequal length of rows in the maze
        if len(k) != len(coords[0]):
            raise ValueError("maze must have the same length of rows")
    for i in range(len(coords)):
        for j in range(len(coords[i])):
            if coords[i][j] not in allowed:  # error handling for unallowed signs
                raise ValueError("forbidden signs at the loaded maze")
            if coords[i][j] == "S" and started:  # error handling for more than 1 S
                raise ValueError("maze has another S, only one is allowed")
            if coords[i][j] == "E" and ended:  # error handling for more than 1 E
                raise ValueError("maze has another E, only one is allowed")
            if coords[i][j] == "S":  # marking the start
                started = True
            elif coords[i][j] == "E":  # marking the end
                ended = True
    if not ended or not started:
        raise ValueError("maze must have the start and the end")  # error handling for less than 1 E or S

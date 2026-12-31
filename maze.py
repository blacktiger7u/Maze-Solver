class maze: # the grid of rows and row is the list of signs
    def __init__(self, coords):
        self.coords = coords # the grid inside object
    def out_of_grid(self,i,j): #function error handling out of the grid exception
        if i < 0 or i >= len(self.coords): # row below zero or after the last row
            return True # outside the grid
        if j < 0 or j >= len(self.coords[i]): # column below zero or after the last row
            return True
        return False #inside the grid

class mazesolver:
    def __init__(self, maze): #runs when the object is made
        self.maze = maze #solver keeps the maze so the solve function can use it

    def solve(self): #function which solves the path of a maze
        coords = []
        for line in self.maze.coords:
            coords.append(line.copy())
        self.solved = coords #saves the copy of coords
        started = False
        path = []
        visited = set() #cells that are visited so it doesn't go there again
        for i in range(len(coords)):
            for j in range(len(coords[i])):
                if coords[i][j] == "S": #marking the start
                    started = True
                    start = (i, j)
                    minstarti = i
                    minstartj = j
                elif coords[i][j] == "E": #marking the end
                    end = (i, j) # end position
        path.append(start) # routs starts from S
        visited.add(start) # adds S to visited coords
        i = minstarti
        j = minstartj
        while started:
            if (i,j) == end:
                break
            if not self.maze.out_of_grid(i-1,j) and (i-1,j) not in visited and (coords[i-1][j] == " " or coords[i-1][j] == "E"):
                i-=1
            elif not self.maze.out_of_grid(i+1,j) and (i+1,j) not in visited and (coords[i+1][j] == " " or coords[i+1][j] == "E"):
                i+=1
            elif not self.maze.out_of_grid(i,j-1) and (i,j-1) not in visited and (coords[i][j-1] == " " or coords[i][j-1] == "E"):
                j-=1
            elif  not self.maze.out_of_grid(i,j+1) and (i,j+1) not in visited and (coords[i][j+1] == " " or coords[i][j+1] == "E"):
                j+=1
            else: # if no way to go
                if coords[i][j] == "*":
                    coords[i][j] = "." # temporary mark for the no-way cells
                path.pop() #remove the last step from the path
                if len(path) == 0: # no route
                    return False
                i = path[-1][0] # row of last cell
                j = path[-1][1] # column of last cell
                continue
            path.append((i,j)) # add the move to path and visited
            visited.add((i,j))
            if coords[i][j] == " ":
                coords[i][j] = "*" # its a part of the route
        return path
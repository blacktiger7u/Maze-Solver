from interface import choose_file, print_maze
from maze_files import load_file
from maze import maze, mazesolver
import pygame as pg


def mazesolverdisplay(coords):  # solves the maze and returns what to show
    maze2 = maze(coords)  # maze object
    solver = mazesolver(maze2)
    try:
        path = solver.solve()  # it tries to find the path
    except ValueError as bug:
        return coords, str(bug)  # draws the original maze and displays an error
    print_maze(coords, path, solver.solved)
    if not path:
        return coords, "there is no path"
    return solver.solved, f"route length: {len(path) - 1}"


def display(available, message):  # display with files
    pg.display.set_caption("Maze Solver")  # window title
    screen = pg.display.set_mode((480, len(available) * 30 + 100))  # scalable interface
    clock = pg.time.Clock()  # limits the fps
    font = pg.font.SysFont("Arial", 20)
    selected = 0
    while True:  # EVENT VIEW
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return None
            if event.type == pg.KEYDOWN:
                if (event.key == pg.K_DOWN or event.key == pg.K_s or event.key == pg.K_d):
                    selected += 1
                    if selected == len(available):
                        selected = 0
                elif (event.key == pg.K_UP or event.key == pg.K_w or event.key == pg.K_a):
                    selected -= 1
                    if selected < 0:
                        selected = len(available) - 1
                elif (event.key == pg.K_KP_ENTER or event.key == pg.K_SPACE or event.key == pg.K_RETURN):
                    return available[selected]

        screen.fill((64, 64, 64))  # grey background color
        for i in range(len(available)):  # lists the file and highlights the selected one
            if i == selected:
                color = "green"
            else:
                color = "white"
            img = font.render(available[i], True, color)
            screen.blit(img, (50, i * 30 + 20))
        img = font.render(message, True, "white")
        screen.blit(img, (50, len(available) * 30 + 50))
        pg.display.flip()
        clock.tick(60)  # max60 fps


def guimaze(coords):
    og = coords
    pixel = 20
    a = len(coords)
    b = len(coords[0])
    w = b * pixel + 50
    l = pixel * a + 100
    if w < 600:
        w = 600
    screen = pg.display.set_mode((w, l))
    clock = pg.time.Clock()
    font = pg.font.SysFont("Arial", 20)
    message = "to solve press space"
    message2 = "Yellow - Start, Blue - End, Green - Path, Black - Wall"

    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_KP_ENTER or event.key == pg.K_SPACE or event.key == pg.K_RETURN:
                    coords, message = mazesolverdisplay(og)  # draws the solved maze
                elif event.key == pg.K_BACKSPACE or event.key == pg.K_x:
                    running = False  # comes back
        screen.fill((64, 64, 64))

        for i in range(a):
            for j in range(len(coords[i])):
                if coords[i][j] == "S":
                    color = "yellow"
                elif coords[i][j] == "E":
                    color = "blue"
                elif coords[i][j] == "#":
                    color = "black"
                elif coords[i][j] == "*":
                    color = "green"
                else:
                    color = "white"
                pg.draw.rect(screen, color, (j * pixel, i * pixel, pixel, pixel))

        img = font.render(message, True, "white")
        screen.blit(img, (10, a * pixel + 20))
        img = font.render(message2, True, "white")
        screen.blit(img, (10, a * pixel + 40))
        pg.display.flip()
        clock.tick(60)


def run():
    pg.init()  # starts the pygame
    available = choose_file()  # txt files
    message = ""
    choice = display(available, message)  # shows the list
    while choice is not None:
        try:
            coords = load_file(choice)
            guimaze(coords)
            message = ""
        except UnicodeDecodeError:
            message = "file is not in UTF-8"
        except ValueError as bug:
            print(bug)
            message = str(bug)
        choice = display(available, message)  # back to the list
    pg.quit()

# Python Project: Maze Solver


## Project information
### Name and student number

Jacek Malczewski/268022

### Python version

Python 3.15.2
### Launch instruction


```
pip install -r requirements.txt
```

Run from the project folder main.py



### Maze  format and interface controls

| Character/Color      | Meaning              |
| -------------------- | -------------------- |
| `#`/Black            | Wall                 |
| ` `/White            | Open corridor        |
| `S`/Yellow           | Start                |
| `E`/Darkblue         | Exit                 |

| Key                  | Usage                |
| -------------------- | -------------------- |
| `arrow-down`,`s`,`d` | next file choice     |
| `arrow-up`,`w`,`a`   | previous file choice |
| `enter`,`space`      | choose the file      |
| `backspace`,`x`      | exit                 |
| `space`              | solve chosen file    |

### implemented extensions
for the gui program uses pygame-ce==2.5.8 - it give the Graphical User Interface for the program

### algorithm and shortest-route guarantee

Algorithm used in this maze solver is DFS(Depth-First-Search). Algorithm goes as far as it can in each branch
until it finds the correct path(end).

**Algorithm used does NOT always provide the shortest route.**
### module/class responsibilities

`main.py` - is starts the whole program; if it cant access pygame it will switch to ascii mode
`maze_files.py` - reads the maze and validates the maze
`maze.py` - responsible for pathfinding logic and sends the output to interface and gui
`interface.py` - text gui
`gui.py` - uses pygame to display solved maze and messages 

### test results
| Test              | Input                         | Output                                  |
| ----------------- | ----------------------------- | --------------------------------------- |
| `01_simple`       | ![img.png](img/img.png)       | ![img_1.png](img/img_1.png)             |
| `02_branches`     | ![img_2.png](img/img_2.png)   | ![img_3.png](img/img_3.png)             |
| `03_cycle`        | ![img_4.png](img/img_4.png)   | ![img_5.png](img/img_5.png)             |
| `04_no_solution`  | ![img_6.png](img/img_6.png)   | there is no possible route              |
| `05_no_start`     | ![img_8.png](img/img_8.png)   | maze must have the start and the end    |
| `06_no_end`       | ![img_9.png](img/img_9.png)   | maze must have the start and the end    |
| `07_uneven_grid`  | ![img_10.png](img/img_10.png) | maze must have the same length of rows  |
| `08_leaking_grid` | ![img_7.png](img/img_7.png)   | there is no possible route              |
| `09_unallowed`    | ![img_11.png](img/img_11.png) | forbidden signs at the loaded maze      |
| `10_two_S`        | ![img_12.png](img/img_12.png) | maze has another S, only one is allowed |
| `11_bad_file`     | ![img_13.png](img/img_13.png) | file is not in UTF-8                    |
| `12_solved`       | ![img_14.png](img/img_14.png) | forbidden signs at the loaded maze      |
| `13_empty`        | ![img_15.png](img/img_15.png) | maze is empty                           |

## known limitations, and consulted sources

### known limitations
Algorithm used does NOT always provide the shortest route.
gui doesnt work onclick - you only can use the keyboard

### consulted sources
Matura informatyka 2026 maj (poziom rozszerzony) task 4 - corporation
https://www.pygame.org/docs/
https://www.youtube.com/watch?v=Urx87-NMm6c
https://www.w3schools.com/python/python_try_except.asp
https://www.geeksforgeeks.org/python/python-object/

try:
    from gui import run
except ImportError as bug:
    print(bug)
    from interface import asciisolve as run
run()

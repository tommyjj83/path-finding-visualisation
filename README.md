# path-finding-visualisation

## Description
This Python project visualises how various path-finding algorithms advance. The user can see the start and end positions, closed, opened, and unreached fields, and the final path found. All of that is visualised in a GUI window.

Algorithms supported are BFS, DFS, Random search, Greedy algorithm, and A*. However, the code is written in a way that adding a new algorithm is pretty easy; the algorithm only needs to be implemented, and it can use prepared classes and methods to visualise its advancement.

Algorithms which rely on heuristics can be supplied with one of two already implemented heuristics or with new heuristics that can be easily added to the source code.

For comparison, the total number of nodes expanded and the length of the path found are printed to the console. 

## Dependencies
All dependencies are in the requirements.txt file. Run
```
pip install -r requirements.txt
```
to install them. Optionally activate a virtual environment.

## Startup
The algorithm to be used as well as the input grid on which the search will be performed can be specified as an argument when running the application. See help (-h) for reference.

To see the syntax of input files with a grid to search on, see examples in datasets/ directory.

## Author
This project is created by Tomáš Jaroš, tomasek.jaros@seznam.cz, and @tommyjj83 on GitHub.
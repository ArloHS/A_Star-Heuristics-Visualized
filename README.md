# A* Pathfinding Project

## Overview
This project implements the A* pathfinding algorithm to solve maze and map-based pathfinding problems. It uses Pygame to animate the exploration and solution paths for mazes (grid-based) and maps (graph-based with city coordinates). Experiments can be run to compare different heuristics and scenarios.

## Prerequisites
- Python 3.8 or higher
- Virtualenv
- Dependencies (listed in requirements.txt):
  - pygame
  - numpy
- A terminal or command-line interface

# Setup Instructions

## 1. Set Up the Virtual Environment
From the project root directory, activate the virtual environment:
# On Windows
.\venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

If the virtual environment doesn't exist, create it:
python -m venv venv

## 2. Install Dependencies
With the virtual environment activated, install the required packages:
pip install -r requirements.txt

## Project Structure
- data/: Contains input data for maze and map problems.
  - data/maze_analysis/: Scripts and data for maze pathfinding analysis.
  - data/map_analysis/: Scripts and data for map pathfinding analysis.
- src/: Source code, including utils.py (A* visualization functions) and main.py (experiment runner).
- requirements.txt: Lists project dependencies.
- venv/: Virtual environment directory.

# Running the Analyses

## Maze Analysis
To run the maze pathfinding analysis:
1. Navigate to the data/maze_analysis directory:
   cd data/maze_analysis
2. Run the maze analysis script (replace maze_analysis.py with the actual script name if different):
   python maze_analysis.py
This will execute the A* algorithm on maze inputs using Manhattan or Euclidean heuristics and display animations.

## Map Analysis
To run the map pathfinding analysis:
1. Navigate to the data/map_analysis directory:
   cd data/map_analysis
2. Run the map analysis script (replace map_analysis.py with the actual script name if different):
   python map_analysis.py
This will execute the A* algorithm on graph-based map data and visualize the exploration and path.

## Running Experiments
To run experiments:
1. Return to the project root directory:
   cd ../..
2. Run the main experiment script:
   python src/main.py
This script runs multiple maze and map scenarios, logging results and generating visualizations.


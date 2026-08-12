*This project has been created as part
of the 42 curriculum by evieito- and smikhail.

# A-Maze-ing 🌀

## Description

A-Maze-ing is a maze generator written in Python 3. Given a configuration file,
it randomly generates a maze, optionally **perfect** (one unique path between
entry and exit), and writes it to a file using a hexadecimal wall encoding.

The maze is displayed interactively in the terminal with ASCII art, showing
walls, entry/exit, and the shortest solution path. A hidden **"42" pattern** is
embedded in the maze as a tribute to the 42 network.

## Instructions

### Requirements

- Python 3.10 or later
- `flake8` and `mypy` (for linting)
- `build` (for building the pip package)

### Installation

```bash
make install
```

### Run

```bash
make run
# or directly:
python3 a_maze_ing.py config.txt
```

### Debug mode

```bash
make debug
```

### Lint

```bash
make lint
```

### Clean

```bash
make clean
```

---

## Configuration File Format

The configuration file uses `KEY=VALUE` pairs (one per line). Lines starting
with `#` are comments and are ignored.

| Key           | Required | Description                                  | Example           |
|---------------|----------|----------------------------------------------|-------------------|
| `WIDTH`       | ✅       | Maze width (number of columns)               | `WIDTH=20`        |
| `HEIGHT`      | ✅       | Maze height (number of rows)                 | `HEIGHT=15`       |
| `ENTRY`       | ✅       | Entry cell coordinates `x,y`                 | `ENTRY=0,0`       |
| `EXIT`        | ✅       | Exit cell coordinates or `AUTO`              | `EXIT=AUTO`       |
| `OUTPUT_FILE` | ✅       | Output filename                              | `OUTPUT_FILE=maze.txt` |
| `PERFECT`     | ✅       | `True` = one unique path; `False` = multiple | `PERFECT=True`    |
| `SEED`        | ❌       | Integer seed for reproducibility             | `SEED=42`         |

---

## Maze Generation Algorithm

### Algorithm: Recursive Backtracker (DFS)

This algorithm builds a **perfect** maze by carving passages:

1. Start at the entry cell, mark it as visited.
2. Randomly shuffle the four cardinal directions.
3. For each direction, if the neighbour exists and is unvisited:
   - Remove the wall between the current cell and the neighbour.
   - Recurse into the neighbour.
4. If no unvisited neighbours exist, backtrack.

### Why this algorithm?

- **Simple to implement** — pure recursion, easy to understand and debug.
- **Guarantees connectivity** — every cell is reachable.
- **Generates perfect mazes** by default — exactly one path between any two cells.
- For non-perfect mazes, extra walls are randomly removed after generation.

### Output file format

```
# Hexadecimal grid (one row per line, one hex digit per cell)
FA3B2C...

# Empty line, then:
0,0          ← entry (x,y)
19,14        ← exit (x,y)
NESSSEWWWN   ← shortest path (N/E/S/W letters)
```

Each hex digit encodes walls via bits:
- bit 0 → North closed
- bit 1 → East closed
- bit 2 → South closed
- bit 3 → West closed

---

## Reusable Module

The maze generation logic is available as a standalone pip package: **mazegen**.

### Build the package

```bash
python3 -m venv venv
source venv/bin/activate
pip install build
python3 -m build
# Creates dist/mazegen-1.0.0-py3-none-any.whl
```

### Install and use

```bash
pip install dist/mazegen-1.0.0-py3-none-any.whl
```

```python
from mazegen import MazeGenerator

gen = MazeGenerator(
    width=20, height=15,
    entry=(0, 0), exit_=(19, 14),
    perfect=True, seed=42,
)
gen.generate()
grid = gen.get_grid()   # list[list[int]] — hex-encoded wall data
path = gen.solve()      # list of 'N','E','S','W'
```

---

## Visual Representation

The terminal display shows:

- `█` walls (coloured)
- `E` = entry (green)
- `X` = exit (red)
- `·` = solution path (teal, toggle with `p`)
- Solid coloured background = '42' pattern

### Interactive commands (single keypress, no Enter needed)

| Key | Action |
|-----|--------|
| `r` | Re-generate a new random maze |
| `p` | Show/hide the shortest path |
| `c` | Cycle wall colour |
| `b` | Toggle crazy rainbow colour mode |
| `q` | Quit |

---

## Resources

- [Maze generation algorithms — Wikipedia](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Recursive Backtracker — Jamis Buck](http://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracker.html)
- [BFS algorithm — Wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Python packaging guide — PyPA](https://packaging.python.org/)
- [mypy documentation](https://mypy.readthedocs.io/)
- [flake8 documentation](https://flake8.pycqa.org/)

### AI usage

AI (Antigravity / Gemini) was used during this project to:
- **Plan** the overall architecture and explain concepts like type hints, BFS,
  and the hexadecimal encoding format.
- **Draft** initial implementations of `maze_generator.py` and `a_maze_ing.py`.
- All generated code was reviewed, tested, and understood before inclusion.

---

## Team and project management

### Team

| Member | Role |
|--------|------|
| smikhail | CEO 50% |
| evieito- | CEO 50% |

### Planning

1. Read and analysed the subject thoroughly.
2. Planned architecture: separate generator module, main script, pip package.
3. Implemented `maze_generator.py` first (core logic).
4. Added `a_maze_ing.py` with config parsing and ASCII display.
5. Packaged the generator as `mazegen` for pip.

### What worked well

- Recursive Backtracker is reliable and simple to debug.
- Clear separation between the generator module and the main program.

### What could be improved

- Supporting multiple generation algorithms (Prim's, Kruskal's).
- Adding animation during maze generation (bonus).

### Tools used

- Python 3.10+, mypy, flake8, setuptools/build
- AI assistant for planning and drafting

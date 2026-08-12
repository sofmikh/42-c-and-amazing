"""Maze generator module — reusable standalone module.

This module provides the MazeGenerator class which generates mazes using
the Recursive Backtracker (iterative DFS) algorithm. It can be imported
in any project.

Basic usage::

    from maze_generator import MazeGenerator

    gen = MazeGenerator(
        width=20,
        height=15,
        entry=(0, 0),
        exit_=(19, 14),
        perfect=True,
        seed=42,
    )
    gen.generate()
    grid = gen.get_grid()   # list[list[int]], hex-encoded walls
    path = gen.solve()      # list of 'N','E','S','W' directions
"""

import random
from collections import deque
from typing import Optional


# ──────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────

# Bit index for each wall direction (used with >> and &)
NORTH: int = 0   # bit 0 → value 1
EAST: int = 1    # bit 1 → value 2
SOUTH: int = 2   # bit 2 → value 4
WEST: int = 3    # bit 3 → value 8

# All walls closed
ALL_WALLS: int = 0xF  # 0b1111 = 15

# Opposite direction for each direction
OPPOSITE: dict[int, int] = {
    NORTH: SOUTH,
    SOUTH: NORTH,
    EAST: WEST,
    WEST: EAST,
}

# (row_delta, col_delta) for each direction
DELTA: dict[int, tuple[int, int]] = {
    NORTH: (-1, 0),
    EAST:  (0,  1),
    SOUTH: (1,  0),
    WEST:  (0, -1),
}

# Letter representation for output file
DIR_LETTER: dict[int, str] = {
    NORTH: 'N',
    EAST: 'E',
    SOUTH: 'S',
    WEST: 'W',
}

# Minimum maze size to draw the "42" pattern (7 rows tall, 12 cols wide)
MIN_WIDTH_FOR_42: int = 14
MIN_HEIGHT_FOR_42: int = 10

# Pixel shapes for "4" and "2" as (row, col) offsets of solid cells
# Each shape is 7 rows × 5 cols
_SHAPE_4: list[list[int]] = [
    [1, 4],
    [1, 4],
    [1, 4],
    [1, 2, 3, 4],
    [4],
    [4],
    [4],
]

_SHAPE_2: list[list[int]] = [
    [0, 1, 2, 3],
    [3],
    [3],
    [0, 1, 2, 3],
    [0],
    [0],
    [0, 1, 2, 3],
]


# ──────────────────────────────────────────────────────────────────────
# MazeGenerator class
# ──────────────────────────────────────────────────────────────────────

class MazeGenerator:
    """Generate a random maze using iterative DFS (Recursive Backtracker).

    Each cell in the grid stores an integer from 0 to 15 where each bit
    indicates whether the wall in that direction is CLOSED (1) or OPEN (0):

        bit 0 (value 1)  = North wall
        bit 1 (value 2)  = East wall
        bit 2 (value 4)  = South wall
        bit 3 (value 8)  = West wall

    Example: 0xF (= 15 = 0b1111) means all walls closed.
             0x0 (= 0  = 0b0000) means all walls open.

    Args:
        width:   Number of columns.
        height:  Number of rows.
        entry:   (col, row) of the maze entrance.
        exit_:   (col, row) of the maze exit.
        perfect: True → exactly one path between any two cells.
                 False → extra walls are removed to allow loops.
        seed:    Optional seed for reproducibility.
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_: tuple[int, int],
        perfect: bool = True,
        seed: Optional[int] = None,
    ) -> None:
        """Initialise all cells with every wall closed."""
        self.width = width
        self.height = height
        self.entry = entry    # (col, row)
        self.exit_ = exit_    # (col, row)
        self.perfect = perfect
        self.rng = random.Random(seed)

        # grid[row][col] — start fully closed
        self.grid: list[list[int]] = [
            [ALL_WALLS] * width for _ in range(height)
        ]
        # Set of (row, col) cells that form the "42" pattern (impassable)
        self._blocked: set[tuple[int, int]] = set()

    # ── Public API ───────────────────────────────────────────────────

    def generate(self) -> None:
        """Generate the maze.

        Steps:
            1. Compute which cells form the "42" pattern (they stay closed).
            2. Carve passages with iterative DFS, skipping the "42" cells.
            3. Open extra walls if the maze is not perfect.
            4. Close walls to prevent 3×3 open areas.
            5. Open the border wall at entry and exit.
        """
        self._blocked = self._get_42_cells()
        self._carve_passages_iterative(self._blocked)
        if not self.perfect:
            self._open_extra_walls(self._blocked)
        self._enforce_corridor_width(self._blocked)
        # self._open_border_at_entry_exit()

    def _get_42_cells(self) -> set[tuple[int, int]]:
        """Compute the set of (row, col) cells that form the '42' pattern.

        Returns an empty set (and prints a warning) if the maze is too small.

        Returns:
            Set of (row, col) tuples for cells that must stay fully closed.
        """
        if self.width < MIN_WIDTH_FOR_42 or self.height < MIN_HEIGHT_FOR_42:
            print(
                f"Warning: maze too small for '42' pattern "
                f"(need ≥{MIN_WIDTH_FOR_42}×{MIN_HEIGHT_FOR_42})."
            )
            return set()

        digit_h = 7
        digit_w = 5
        gap = 2
        total_w = digit_w + gap + digit_w

        start_col = (self.width - total_w) // 2
        start_row = (self.height - digit_h) // 2

        cells: set[tuple[int, int]] = set()

        for r_off, pixels in enumerate(_SHAPE_4):
            for c_off in pixels:
                rc = start_row + r_off
                cc = start_col + c_off
                if 0 <= rc < self.height and 0 <= cc < self.width:
                    cells.add((rc, cc))

        offset = digit_w + gap
        for r_off, pixels in enumerate(_SHAPE_2):
            for c_off in pixels:
                rc = start_row + r_off
                cc = start_col + offset + c_off
                if 0 <= rc < self.height and 0 <= cc < self.width:
                    cells.add((rc, cc))

        return cells

    def get_grid(self) -> list[list[int]]:
        """Return a copy of the maze grid.

        Returns:
            2D list (row-major) where each integer encodes wall state.
        """
        return [row[:] for row in self.grid]

    def get_blocked_cells(self) -> set[tuple[int, int]]:
        """Return the set of (row, col) cells occupied by the '42' pattern.

        These cells are fully closed (value 0xF) and cannot be traversed.
        Call generate() first.

        Returns:
            Set of (row, col) tuples.
        """
        return set(self._blocked)

    def solve(self) -> list[str]:
        """Find the shortest path from entry to exit using BFS.

        Returns:
            List of direction characters ('N', 'E', 'S', 'W') for the
            shortest path. Empty list if no path exists.
        """
        start_r, start_c = self.entry[1], self.entry[0]
        goal_r, goal_c = self.exit_[1], self.exit_[0]

        # BFS: queue of ((row, col), path_so_far)
        queue: deque[tuple[tuple[int, int], list[str]]] = deque()
        queue.append(((start_r, start_c), []))
        visited: set[tuple[int, int]] = {(start_r, start_c)}

        while queue:
            (row, col), path = queue.popleft()

            if row == goal_r and col == goal_c:
                return path

            for direction, (dr, dc) in DELTA.items():
                # Wall is OPEN if its bit is 0
                if not (self.grid[row][col] >> direction & 1):
                    nr, nc = row + dr, col + dc
                    # Bounds check: don't leave the maze grid
                    if not (0 <= nr < self.height and 0 <= nc < self.width):
                        continue
                    if (nr, nc) not in visited:
                        visited.add((nr, nc))
                        queue.append(
                            ((nr, nc), path + [DIR_LETTER[direction]])
                        )

        return []

    # ── Private helpers ──────────────────────────────────────────────

    def _carve_passages_iterative(
        self, blocked: set[tuple[int, int]]
    ) -> None:
        """Iterative DFS maze carver (avoids Python recursion limit).

        Blocked cells (the '42' pattern) are pre-marked as visited so
        the DFS never enters them, leaving them fully closed.

        Args:
            blocked: Set of (row, col) cells that must not be carved.
        """
        visited: list[list[bool]] = [
            [False] * self.width for _ in range(self.height)
        ]

        # Pre-mark blocked cells so DFS never enters them
        for br, bc in blocked:
            visited[br][bc] = True

        start_r = self.entry[1]
        start_c = self.entry[0]

        stack: list[tuple[int, int]] = [(start_r, start_c)]
        visited[start_r][start_c] = True

        while stack:
            row, col = stack[-1]

            # Collect unvisited, non-blocked neighbours
            neighbours: list[tuple[int, int, int]] = []
            for direction, (dr, dc) in DELTA.items():
                nr, nc = row + dr, col + dc
                if (
                    0 <= nr < self.height
                    and 0 <= nc < self.width
                    and not visited[nr][nc]
                ):
                    neighbours.append((direction, nr, nc))

            if not neighbours:
                # Dead end — backtrack
                stack.pop()
            else:
                # Pick a random unvisited neighbour
                direction, nr, nc = self.rng.choice(neighbours)

                # Remove wall: current cell loses this direction's wall
                self.grid[row][col] &= ~(1 << direction)
                # Neighbour loses the opposite wall
                self.grid[nr][nc] &= ~(1 << OPPOSITE[direction])

                visited[nr][nc] = True
                stack.append((nr, nc))

    def _open_extra_walls(
        self, blocked: set[tuple[int, int]]
    ) -> None:
        """Open additional random walls to create loops (non-perfect mode).

        Args:
            blocked: Cells that must not be modified.
        """
        extra = max(1, (self.width * self.height) // 7)
        opened = 0
        attempts = 0
        max_attempts = extra * 20

        while opened < extra and attempts < max_attempts:
            attempts += 1
            row = self.rng.randint(0, self.height - 2)
            col = self.rng.randint(0, self.width - 2)
            direction = self.rng.choice([SOUTH, EAST])
            dr, dc = DELTA[direction]
            nr, nc = row + dr, col + dc

            # Never open walls involving blocked (42-pattern) cells
            if (row, col) in blocked or (nr, nc) in blocked:
                continue

            if self.grid[row][col] >> direction & 1:
                self.grid[row][col] &= ~(1 << direction)
                self.grid[nr][nc] &= ~(1 << OPPOSITE[direction])
                opened += 1

    def _enforce_corridor_width(
        self, blocked: set[tuple[int, int]]
    ) -> None:
        """Prevent corridors wider than 2 cells (no 3×3 open areas).

        Args:
            blocked: Cells that must not be modified.
        """
        for row in range(self.height - 2):
            for col in range(self.width - 2):
                if self._is_open_3x3(row, col):
                    # Close the south wall of (row, col+1) if not blocked
                    r1, c1 = row, col + 1
                    r2, c2 = row + 1, col + 1
                    if (r1, c1) not in blocked and (r2, c2) not in blocked:
                        self.grid[r1][c1] |= (1 << SOUTH)
                        self.grid[r2][c2] |= (1 << NORTH)

    def _is_open_3x3(self, row: int, col: int) -> bool:
        """Return True if the 3×3 block at (row, col) has no internal walls.

        Args:
            row: Top row of the block.
            col: Left column of the block.

        Returns:
            True if every internal passage in the block is open.
        """
        for r in range(row, row + 3):
            for c in range(col, col + 3):
                if c < col + 2 and (self.grid[r][c] >> EAST & 1):
                    return False
                if r < row + 2 and (self.grid[r][c] >> SOUTH & 1):
                    return False
        return True

    def _open_border_at_entry_exit(self) -> None:
        """Open the outer border wall at the entry and exit cells."""
        ec, er = self.entry
        xc, xr = self.exit_
        self._open_border_wall(er, ec)
        self._open_border_wall(xr, xc)

    def _open_border_wall(self, row: int, col: int) -> None:
        """Open exactly one outward-facing wall of a border cell.

        For corner cells, only one wall is opened (priority: N/S first).

        Args:
            row: Row index.
            col: Column index.
        """
        if row == 0:
            self.grid[row][col] &= ~(1 << NORTH)
        elif row == self.height - 1:
            self.grid[row][col] &= ~(1 << SOUTH)
        elif col == 0:
            self.grid[row][col] &= ~(1 << WEST)
        elif col == self.width - 1:
            self.grid[row][col] &= ~(1 << EAST)

"""A-Maze-ing — terminal maze viewer.

Usage: python3 a_maze_ing.py config.txt
Keys:  r=new maze  p=path  c=color  b=crazy  q=quit

No external packages needed. Works on any Unix terminal.
"""

import sys
import os
import time
import tty
import termios
import select
import random
from typing import Optional

from maze_generator import MazeGenerator


# ── ANSI escape codes ──────────────────────────────────────

RST = "\033[0m"
BOLD = "\033[1m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
HOME = "\033[H"
CLR_LINE = "\033[K"


def bg(r: int, g: int, b: int) -> str:
    """Background colour."""
    return f"\033[48;2;{r};{g};{b}m"


def fg(r: int, g: int, b: int) -> str:
    """Foreground colour."""
    return f"\033[38;2;{r};{g};{b}m"


# ── Colour constants ───────────────────────────────────────

BG_VOID = bg(6, 8, 20)

PALETTES = [
    (40, 110, 230),
    (220, 50, 50),
    (30, 180, 80),
    (150, 60, 200),
    (220, 140, 0),
]

GOLD = (240, 180, 0)
C_ENTRY = fg(40, 220, 80)
C_EXIT = fg(255, 70, 70)
C_PATH = fg(0, 230, 190)


# ── Config parsing ─────────────────────────────────────────

def parse_config(path: str) -> dict[str, str]:
    """Read KEY=VALUE config file, ignore comments and blanks."""
    cfg: dict[str, str] = {}
    try:
        with open(path) as f:
            for n, raw in enumerate(f, 1):
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    print(f"Error: bad syntax line {n}")
                    sys.exit(1)
                k, _, v = line.partition("=")
                cfg[k.strip()] = v.strip().strip('"')
    except FileNotFoundError:
        print(f"Error: '{path}' not found")
        sys.exit(1)
    except OSError as e:
        print(f"Error reading '{path}': {e}")
        sys.exit(1)
    return cfg


def load_config(
    cfg: dict[str, str],
) -> tuple[int, int, tuple[int, int], tuple[int, int],
           str, bool, Optional[int]]:
    """Validate config and return typed values."""
    for k in ("WIDTH", "HEIGHT", "ENTRY", "OUTPUT_FILE", "PERFECT"):
        if k not in cfg:
            print(f"Error: missing '{k}' in config")
            sys.exit(1)

    try:
        w = int(cfg["WIDTH"])
        h = int(cfg["HEIGHT"])
    except ValueError:
        print("Error: WIDTH/HEIGHT must be integers")
        sys.exit(1)

    if w < 2 or h < 2:
        print("Error: WIDTH/HEIGHT must be >= 2")
        sys.exit(1)

    try:
        entry = tuple(int(x) for x in cfg["ENTRY"].split(","))
    except ValueError:
        print("Error: ENTRY must be x,y integers")
        sys.exit(1)

    exit_raw = cfg.get("EXIT", "AUTO").strip().upper()
    if exit_raw == "AUTO":
        exit_: tuple[int, int] = (w - 1, h - 1)
    else:
        try:
            exit_ = tuple(int(x) for x in exit_raw.split(","))  # type: ignore
        except ValueError:
            print("Error: EXIT must be x,y or AUTO")
            sys.exit(1)

    if len(entry) != 2 or len(exit_) != 2:
        print("Error: coordinates must have 2 values")
        sys.exit(1)

    ex, ey = entry[0], entry[1]
    xx, xy = exit_[0], exit_[1]
    if not (0 <= ex < w and 0 <= ey < h):
        print(f"Error: ENTRY ({ex},{ey}) out of bounds")
        sys.exit(1)
    if not (0 <= xx < w and 0 <= xy < h):
        print(f"Error: EXIT ({xx},{xy}) out of bounds")
        sys.exit(1)
    if entry == exit_:
        print("Error: ENTRY and EXIT must differ")
        sys.exit(1)

    perfect_raw = cfg["PERFECT"].strip().lower()
    if perfect_raw not in ("true", "false"):
        print("Error: PERFECT must be True or False")
        sys.exit(1)
    perfect = perfect_raw == "true"
    seed: Optional[int] = None
    if "SEED" in cfg:
        try:
            seed = int(cfg["SEED"])
        except ValueError:
            print("Error: SEED must be integer")
            sys.exit(1)

    return (w, h, (ex, ey), (xx, xy),
            cfg["OUTPUT_FILE"].strip(), perfect, seed)


# ── Maze building ──────────────────────────────────────────

def build_maze(
    w: int, h: int,
    entry: tuple[int, int],
    exit_: tuple[int, int],
    perfect: bool,
    seed: Optional[int],
    outfile: str,
) -> tuple[list[list[int]], list[str], set[tuple[int, int]]]:
    """Generate, solve and write a maze."""
    gen = MazeGenerator(
        width=w, height=h,
        entry=entry, exit_=exit_,
        perfect=perfect, seed=seed,
    )
    gen.generate()
    grid = gen.get_grid()
    path = gen.solve()
    blocked = gen.get_blocked_cells()

    try:
        with open(outfile, "w") as f:
            for row in grid:
                f.write("".join(format(c, "X") for c in row) + "\n")
            f.write("\n")
            f.write(f"{entry[0]},{entry[1]}\n")
            f.write(f"{exit_[0]},{exit_[1]}\n")
            f.write("".join(path) + "\n")
    except OSError as e:
        print(f"Error writing '{outfile}': {e}")
        sys.exit(1)

    return grid, path, blocked


# ── Renderer ───────────────────────────────────────────────

def render(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: list[str],
    show_path: bool,
    blocked: set[tuple[int, int]],
    wall_rgb: tuple[int, int, int],
    gold_rgb: tuple[int, int, int],
) -> list[str]:
    """Draw maze as coloured blocks. Returns list of lines.

    The outer border is ALWAYS rendered as solid wall blocks,
    so the maze has a clean rectangular frame.
    """
    H, W = len(grid), len(grid[0])
    DH, DW = 2 * H + 1, 2 * W + 1

    # Display grid: 'w'=wall 'o'=open 'g'=42 'e'=entry 'x'=exit 'p'=path
    d: list[list[str]] = [["w"] * DW for _ in range(DH)]

    for r in range(H):
        for c in range(W):
            v = grid[r][c]
            cr, cc = 2 * r + 1, 2 * c + 1
            d[cr][cc] = "g" if (r, c) in blocked else "o"
            if not (v & 1):
                d[cr - 1][cc] = "o"
            if not (v & 2):
                d[cr][cc + 1] = "o"
            if not (v & 4):
                d[cr + 1][cc] = "o"
            if not (v & 8):
                d[cr][cc - 1] = "o"

    # ── Force solid outer border ─────────────────────────────
    # Top and bottom rows: always wall
    for c in range(DW):
        d[0][c] = "w"
        d[DH - 1][c] = "w"
    # Left and right columns: always wall
    for r in range(DH):
        d[r][0] = "w"
        d[r][DW - 1] = "w"

    # Place entry and exit markers inside the maze
    er, ec = entry[1], entry[0]
    xr, xc = exit_[1], exit_[0]
    d[2 * er + 1][2 * ec + 1] = "e"
    d[2 * xr + 1][2 * xc + 1] = "x"

    if show_path and path:
        dm = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
        pr, pc = er, ec
        for step in path:
            dr, dc = dm[step]
            wr = 2 * pr + 1 + dr
            wc = 2 * pc + 1 + dc
            nr, nc = pr + dr, pc + dc
            if d[wr][wc] not in ("e", "x", "g", "w"):
                d[wr][wc] = "p"
            if d[2 * nr + 1][2 * nc + 1] not in ("e", "x", "g"):
                d[2 * nr + 1][2 * nc + 1] = "p"
            pr, pc = nr, nc

    # Render to ANSI strings
    wfg = fg(*wall_rgb)
    gbg = bg(*gold_rgb)
    lines: list[str] = []

    for row in d:
        buf = ""
        for cell in row:
            if cell == "w":
                buf += BG_VOID + wfg + "██"
            elif cell == "o":
                buf += BG_VOID + "  "
            elif cell == "g":
                buf += gbg + "  "
            elif cell == "e":
                buf += BG_VOID + C_ENTRY + BOLD + " E"
            elif cell == "x":
                buf += BG_VOID + C_EXIT + BOLD + " X"
            elif cell == "p":
                buf += BG_VOID + C_PATH + " ·"
        lines.append(buf + RST + CLR_LINE)

    return lines


# ── Input ──────────────────────────────────────────────────

def read_key(timeout: Optional[float] = None) -> Optional[str]:
    """Read one keypress without Enter. Returns None on timeout."""
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        if timeout is not None:
            ready, _, _ = select.select(
                [sys.stdin], [], [], timeout
            )
            if not ready:
                return None
        ch = sys.stdin.read(1)
        return ch.lower() if ch else None
    except Exception:
        # Fallback for non-tty environments
        try:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        except Exception:
            pass
        if timeout is not None:
            return None
        try:
            line = input().strip().lower()
            return line[0] if line else None
        except (EOFError, KeyboardInterrupt):
            return "q"
    finally:
        try:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        except Exception:
            pass


# ── Main loop ──────────────────────────────────────────────

def main() -> None:
    """Parse config, generate maze, run interactive loop."""
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config_file>")
        sys.exit(1)

    cfg = parse_config(sys.argv[1])
    w, h, entry, exit_, outfile, perfect, seed = load_config(cfg)

    print(f"Generating {w}×{h} maze ...")
    grid, path, blocked = build_maze(
        w, h, entry, exit_, perfect, seed, outfile
    )

    show_path = False
    pal_idx = 0
    crazy = False

    # Hide cursor for clean display
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()

    try:
        while True:
            # ── Pick colours ─────────────────────────────────
            if crazy:
                wall_rgb = (
                    random.randint(50, 255),
                    random.randint(50, 255),
                    random.randint(50, 255),
                )
                gold_rgb = (
                    random.randint(50, 255),
                    random.randint(50, 255),
                    random.randint(50, 255),
                )
            else:
                wall_rgb = PALETTES[pal_idx % len(PALETTES)]
                gold_rgb = GOLD

            # ── Render maze ──────────────────────────────────
            maze_lines = render(
                grid, entry, exit_, path,
                show_path, blocked, wall_rgb, gold_rgb,
            )

            # ── Build frame ──────────────────────────────────
            try:
                term_w = os.get_terminal_size().columns
            except OSError:
                term_w = 80
            wfg = fg(*wall_rgb)
            bar_w = min(term_w - 2, 64)
            bar = BG_VOID + wfg + "█" * bar_w + RST + CLR_LINE

            perf = "PERFECT" if perfect else "IMPERFECT"
            ctag = "  ✦ CRAZY" if crazy else ""
            ptag = "ON" if show_path else "OFF"
            plen = f"{len(path)} steps" if path else "No path"

            header = (
                BG_VOID + wfg + BOLD
                + f"█  ◈ A-MAZE-ING │ {w}×{h} │ {perf}{ctag}"
                + RST + CLR_LINE
            )
            footer = (
                BG_VOID + wfg + BOLD
                + f"█  Path: {plen} │ Show: {ptag}"
                + " │ [r]new [p]path [c]color [b]crazy [q]quit"
                + RST + CLR_LINE
            )

            frame = [bar, header, bar, ""]
            frame.extend(maze_lines)
            frame.extend(["", bar, footer, bar, ""])

            # Write entire frame at once — flicker-free
            sys.stdout.write(HOME + "\n".join(frame))
            sys.stdout.flush()

            # ── Wait for key ─────────────────────────────────
            if crazy:
                key = read_key(timeout=0.08)
            else:
                key = read_key()

            # Timeout means crazy colour refresh — same maze
            if key is None:
                continue

            # Handle keys
            if key in ("q", "\x03"):
                break
            elif key == "p":
                show_path = not show_path
            elif key == "c":
                pal_idx += 1
            elif key == "b":
                crazy = not crazy
                if not crazy:
                    os.system("clear")
            elif key == "r":
                seed = int(time.time() * 1000) % 1_000_000
                grid, path, blocked = build_maze(
                    w, h, entry, exit_, perfect, seed, outfile
                )
                os.system("clear")

    finally:
        # Always restore cursor
        sys.stdout.write(SHOW_CURSOR + "\n")
        sys.stdout.flush()
        os.system("clear")
        print("Bye!")


if __name__ == "__main__":
    main()

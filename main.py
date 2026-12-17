"""Fastest maze shortest-path solver (Python 3.13, stdlib only).

Reads the single file in /input/ (<id>.in): several mazes separated by one
empty line, each a rectangular grid of '#', '.', 'S', 'E'. Writes one line
per maze to /output/<id>.out: the shortest 4-directional S->E path length
in moves, or -1 when E is unreachable.

Design (benchmarked against bidirectional BFS, bitset BFS, array queues
and direction packing; this won):
- Level-frontier BFS over a mutable padded bytearray. Newlines are
  translated to '#', so the newline column plus one padding row at the
  top and bottom fence every cell: neighbours are just p-1, p+1, p-W,
  p+W with no bounds or row/column checks.
- Visited cells are overwritten with '#', so "open and unvisited" is a
  single byte comparison and no separate visited structure is needed.
- A wall-free maze is answered directly with the Manhattan distance;
  the '#' membership test is a C-speed scan that exits at the first
  wall, so it costs almost nothing when walls exist.
"""

import os

# Translate table: newline -> '#', turning row separators into wall cells.
_NL_TO_WALL = bytes.maketrans(b"\n", b"#")

_WALL = 35  # ord('#')
_START = 83  # ord('S')
_END = 69  # ord('E')


def solve(maze):
    """Shortest S->E path length in one maze (bytes, rows joined by \\n)."""
    width = maze.find(10)  # first newline ends row 0
    if width < 0:
        width = len(maze)  # single-row maze
    stride = width + 1  # row length including the newline/wall column

    start0 = maze.index(_START)
    end0 = maze.index(_END)

    if _WALL not in maze:
        # No walls: shortest path is the Manhattan distance.
        sr, sc = divmod(start0, stride)
        er, ec = divmod(end0, stride)
        return abs(sr - er) + abs(sc - ec)

    # Padded grid: one wall row above and below; translated newlines form
    # the left/right fences, so every neighbour index stays in bounds.
    grid = bytearray(b"#" * stride + maze.translate(_NL_TO_WALL) + b"#" * stride)
    start = start0 + stride
    end = end0 + stride
    wall = _WALL  # local binding: the loop below reads it per neighbour
    grid[start] = wall  # mark start visited

    frontier = [start]
    distance = 0
    while frontier:
        distance += 1
        nxt = []
        append = nxt.append
        for p in frontier:
            n = p - 1
            if grid[n] != wall:
                if n == end:
                    return distance
                grid[n] = wall
                append(n)
            n = p + 1
            if grid[n] != wall:
                if n == end:
                    return distance
                grid[n] = wall
                append(n)
            n = p - stride
            if grid[n] != wall:
                if n == end:
                    return distance
                grid[n] = wall
                append(n)
            n = p + stride
            if grid[n] != wall:
                if n == end:
                    return distance
                grid[n] = wall
                append(n)
        frontier = nxt
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    if b"\r" in data:  # tolerate CRLF line endings
        data = data.replace(b"\r", b"")
    data = data.strip()
    if data:
        answers = [b"%d" % solve(maze) for maze in data.split(b"\n\n")]
        out = b"\n".join(answers) + b"\n"
    else:
        out = b""
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(out)


main()

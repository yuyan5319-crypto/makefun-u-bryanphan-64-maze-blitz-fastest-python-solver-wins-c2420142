"""64-Maze Blitz -- fastest Python maze solver.

Reads a batch of mazes from /input/<id>.in and writes one shortest-path
length per maze to /output/<id>.out. When no /input file is present it
falls back to reading stdin and writing stdout (the listing's sample
check pipes stdio).

Method: bidirectional breadth-first search, level by level, over a flat
grid padded with walls. Walls are pre-marked in the visited array with
one C-level bytes.translate, so the inner loop is just bytearray lookups
and list appends. The smaller frontier is always expanded next, so open
grids meet in the middle and a boxed-in start or exit is detected as
soon as either side runs out of cells.
"""

import os
import sys

# bytes.translate table for the visited array: every byte maps to 0
# (unvisited open cell) except '#' which maps to 3 (wall).
_TAB = bytearray(256)
_TAB[35] = 3  # ord('#')
_TABLE = bytes(_TAB)


def _solve_one(grid, w, s, e):
    """Shortest 4-directional path length from s to e, or -1.

    grid: flat bytearray of the maze padded with '#' on all sides.
    w: padded row width. s, e: flat indices of 'S' and 'E'.
    seen: 0 = unvisited open cell, 1 = reached from S, 2 = reached
    from E, 3 = wall.
    """
    seen = bytearray(grid.translate(_TABLE))
    seen[s] = 1
    seen[e] = 2
    front_s = [s]
    front_e = [e]
    ds = 0
    de = 0
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            ds += 1
            nxt = []
            append = nxt.append
            for p in front_s:
                q = p - 1
                v = seen[q]
                if v == 0:
                    seen[q] = 1
                    append(q)
                elif v == 2:
                    return ds + de
                q = p + 1
                v = seen[q]
                if v == 0:
                    seen[q] = 1
                    append(q)
                elif v == 2:
                    return ds + de
                q = p - w
                v = seen[q]
                if v == 0:
                    seen[q] = 1
                    append(q)
                elif v == 2:
                    return ds + de
                q = p + w
                v = seen[q]
                if v == 0:
                    seen[q] = 1
                    append(q)
                elif v == 2:
                    return ds + de
            front_s = nxt
        else:
            de += 1
            nxt = []
            append = nxt.append
            for p in front_e:
                q = p - 1
                v = seen[q]
                if v == 0:
                    seen[q] = 2
                    append(q)
                elif v == 1:
                    return ds + de
                q = p + 1
                v = seen[q]
                if v == 0:
                    seen[q] = 2
                    append(q)
                elif v == 1:
                    return ds + de
                q = p - w
                v = seen[q]
                if v == 0:
                    seen[q] = 2
                    append(q)
                elif v == 1:
                    return ds + de
                q = p + w
                v = seen[q]
                if v == 0:
                    seen[q] = 2
                    append(q)
                elif v == 1:
                    return ds + de
            front_e = nxt
    return -1


def solve(data):
    """Solve one whole input batch; return the answers as bytes."""
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        grid = bytearray(b"#" * ((r + 2) * w))
        s = -1
        e = -1
        base = w + 1
        for row in range(r):
            line = toks[i]
            i += 1
            grid[base + row * w: base + row * w + c] = line
            j = line.find(b"S")
            if j >= 0:
                s = base + row * w + j
            j = line.find(b"E")
            if j >= 0:
                e = base + row * w + j
        if s < 0 or e < 0:
            # Malformed maze (the brief guarantees one S and one E):
            # answer -1 for this maze instead of failing the batch.
            out.append("-1")
            continue
        out.append(str(_solve_one(grid, w, s, e)))
    return ("\n".join(out) + "\n").encode()


def main():
    data = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    ins = [nm for nm in names if nm.endswith(".in")]
    if ins:
        with open(os.path.join("/input", ins[0]), "rb") as f:
            data = f.read()
        out_path = os.path.join("/output", ins[0][:-3] + ".out")
    if data is None:
        data = sys.stdin.buffer.read()
    result = solve(data)
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()

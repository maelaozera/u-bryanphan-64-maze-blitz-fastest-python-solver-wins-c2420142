"""Fast exact shortest-path solver for batches of grid mazes.

Reads /input/<id>.in, writes one shortest-path length per maze to
/output/<id>.out.  Pure Python 3.13 standard library, one file.

Method: bidirectional breadth-first search, level by level, over a flat
one-dimensional grid padded with walls, so no bounds checks are needed.
Walls are pre-marked in the visited array (via bytes.translate), so the
inner loop tests a single byte per neighbour.  The two searches expand
one level at a time, alternating sides; the first level in which they
meet yields the shortest distance (the minimum over that level's
meetings), and a side whose frontier empties proves unreachability.
"""

import os

# bytes.translate table: '#' (35) -> 3 (wall), everything else -> 0.
_TRANS = bytes(3 if i == 35 else 0 for i in range(256))


def _expand(frontier, cur, mine, other, vis, dist, width):
    """Expand one BFS level.

    Returns (new frontier, best meeting distance or -1).  Nodes of the
    new frontier sit at distance cur + 1 from this side's origin.
    """
    nxt = cur + 1
    new = []
    append = new.append
    best = -1
    for u in frontier:
        v = u - 1
        m = vis[v]
        if m == 0:
            vis[v] = mine
            dist[v] = nxt
            append(v)
        elif m == other:
            s = nxt + dist[v]
            if best < 0 or s < best:
                best = s
        v = u + 1
        m = vis[v]
        if m == 0:
            vis[v] = mine
            dist[v] = nxt
            append(v)
        elif m == other:
            s = nxt + dist[v]
            if best < 0 or s < best:
                best = s
        v = u - width
        m = vis[v]
        if m == 0:
            vis[v] = mine
            dist[v] = nxt
            append(v)
        elif m == other:
            s = nxt + dist[v]
            if best < 0 or s < best:
                best = s
        v = u + width
        m = vis[v]
        if m == 0:
            vis[v] = mine
            dist[v] = nxt
            append(v)
        elif m == other:
            s = nxt + dist[v]
            if best < 0 or s < best:
                best = s
    return new, best


def _solve_one(lines, pos, r, c):
    """Shortest S->E distance in one maze, or -1 if unreachable."""
    width = c + 2
    # Flat grid padded with a one-cell wall border.
    grid = bytearray(b"#" * (width * (r + 2)))
    base = width + 1
    for i in range(r):
        off = base + i * width
        grid[off:off + c] = lines[pos + i]
    start = grid.find(83)  # 'S'
    end = grid.find(69)  # 'E'
    # 0 = unvisited open cell, 1 = reached from S, 2 = reached from E,
    # 3 = wall (pre-marked, so the search never tests for walls).
    vis = grid.translate(_TRANS)
    dist = [0] * len(grid)
    vis[start] = 1
    vis[end] = 2
    front_s = [start]
    front_e = [end]
    ds = 0
    de = 0
    while front_s and front_e:
        front_s, best = _expand(front_s, ds, 1, 2, vis, dist, width)
        if best >= 0:
            return best
        ds += 1
        front_e, best = _expand(front_e, de, 2, 1, vis, dist, width)
        if best >= 0:
            return best
        de += 1
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    for n in names:
        if n.endswith(".in"):
            name = n
            break
    with open("/input/" + name, "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    total = int(lines[0])
    pos = 1
    out = []
    for _ in range(total):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        out.append(str(_solve_one(lines, pos, r, c)))
        pos += r
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        f.write("\n".join(out).encode() + b"\n")


main()

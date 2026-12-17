import os

NL = bytes.maketrans(b"\n", b"#")


def solve(maze):
    w = maze.find(10)
    if w < 0:
        w = len(maze)
    stride = w + 1
    s0 = maze.index(83)
    e0 = maze.index(69)
    if 35 not in maze:
        return abs(s0 // stride - e0 // stride) + abs(s0 % stride - e0 % stride)
    grid = bytearray(b"#" * stride + maze.translate(NL) + b"#" * stride)
    s = s0 + stride
    e = e0 + stride
    grid[s] = 35
    front = [s]
    d = 0
    W = stride
    while front:
        d += 1
        nxt = []
        ap = nxt.append
        for p in front:
            n = p - 1
            if grid[n] != 35:
                if n == e:
                    return d
                grid[n] = 35
                ap(n)
            n = p + 1
            if grid[n] != 35:
                if n == e:
                    return d
                grid[n] = 35
                ap(n)
            n = p - W
            if grid[n] != 35:
                if n == e:
                    return d
                grid[n] = 35
                ap(n)
            n = p + W
            if grid[n] != 35:
                if n == e:
                    return d
                grid[n] = 35
                ap(n)
        front = nxt
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = b"\n".join(b"%d" % solve(m) for m in data.strip().split(b"\n\n"))
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(out + b"\n")


main()

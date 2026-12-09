import os
import sys

# Bidirectional BFS over a flat grid padded with walls.
# Reads /input/<id>.in (the only file in /input), writes /output/<id>.out.
# Falls back to stdin/stdout only when /input holds no .in file (local sample check).
#
# Each round expands one full level from the side with the smaller frontier.
# A meeting edge (u, v) found while expanding side A gives a candidate path
# dist_A[u] + 1 + dist_B[v]; the best candidate is tracked. The search stops
# as soon as ls + le >= best, where ls/le are the two frontier depths: any
# undiscovered path is at least ls + le long, so the best found is optimal.
# If either frontier empties with no meeting, the mazes are disconnected.

_TRANS = bytes.maketrans(b".SE#", b"\x01\x01\x01\x00")

# The grader mounts the case input at /input and the output at /output
# (docker driver). Under the process driver the same mounts are exposed
# via env vars instead, so honour those first with the mounted paths
# as fallback — this is the pattern the kit's own null entry uses.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve(data):
    lines = data.split(b"\n")
    n = len(lines)
    idx = 0
    while idx < n and lines[idx] == b"":
        idx += 1
    t = int(lines[idx])
    idx += 1
    out = []
    for _ in range(t):
        while idx < n and lines[idx] == b"":
            idx += 1
        r, c = lines[idx].split()
        R = int(r)
        C = int(c)
        idx += 1
        W = C + 2
        grid = bytearray(b"\x00" * W)
        s = -1
        e = -1
        for _row in range(R):
            raw = lines[idx]
            idx += 1
            sp = raw.find(b"S")
            if sp >= 0:
                s = len(grid) + 1 + sp
            ep = raw.find(b"E")
            if ep >= 0:
                e = len(grid) + 1 + ep
            grid += b"\x00"
            grid += raw.translate(_TRANS)
            grid += b"\x00"
        grid += b"\x00" * W
        N = len(grid)
        ds = [-1] * N
        de = [-1] * N
        ds[s] = 0
        de[e] = 0
        fs = [s]
        fe = [e]
        ls = 0
        le = 0
        best = 1 << 30
        ans = -1
        while True:
            if ls + le >= best:
                ans = best
                break
            if len(fs) <= len(fe):
                if not fs:
                    break
                nxt = []
                du = ls + 1
                for u in fs:
                    v = u - W
                    if grid[v]:
                        if ds[v] < 0:
                            dv = de[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                ds[v] = du
                                nxt.append(v)
                    v = u + W
                    if grid[v]:
                        if ds[v] < 0:
                            dv = de[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                ds[v] = du
                                nxt.append(v)
                    v = u - 1
                    if grid[v]:
                        if ds[v] < 0:
                            dv = de[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                ds[v] = du
                                nxt.append(v)
                    v = u + 1
                    if grid[v]:
                        if ds[v] < 0:
                            dv = de[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                ds[v] = du
                                nxt.append(v)
                fs = nxt
                ls += 1
            else:
                if not fe:
                    break
                nxt = []
                du = le + 1
                for u in fe:
                    v = u - W
                    if grid[v]:
                        if de[v] < 0:
                            dv = ds[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                de[v] = du
                                nxt.append(v)
                    v = u + W
                    if grid[v]:
                        if de[v] < 0:
                            dv = ds[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                de[v] = du
                                nxt.append(v)
                    v = u - 1
                    if grid[v]:
                        if de[v] < 0:
                            dv = ds[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                de[v] = du
                                nxt.append(v)
                    v = u + 1
                    if grid[v]:
                        if de[v] < 0:
                            dv = ds[v]
                            if dv >= 0:
                                cand = du + dv
                                if cand < best:
                                    best = cand
                            else:
                                de[v] = du
                                nxt.append(v)
                fe = nxt
                le += 1
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    in_path = None
    out_name = None
    try:
        names = os.listdir(INPUT_DIR)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(INPUT_DIR, name)
            out_name = name[:-3] + ".out"
            break
    if in_path is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open(in_path, "rb") as f:
        data = f.read()
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(OUTPUT_DIR, out_name), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()

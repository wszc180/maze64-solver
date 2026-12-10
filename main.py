import sys
from array import array
from collections import deque

def solve_one(grid, R, C, sr, sc, er, ec):
    # Padded flat grid: '#' border removes all bounds checks in BFS.
    W = C + 2
    flat = bytearray(b"#" * (W * (R + 2)))
    for r in range(R):
        row = grid[r]
        flat[(r + 1) * W + 1:(r + 1) * W + 1 + C] = row[:C]
    start = (sr + 1) * W + sc + 1
    target = (er + 1) * W + ec + 1
    if start == target:
        return 0
    d = array("i", [-1]) * (W * (R + 2))
    d[start] = 0
    dq = deque([start])
    while dq:
        cur = dq.popleft()
        nd = d[cur] + 1
        for nb in (cur - W, cur + W, cur - 1, cur + 1):
            if d[nb] < 0 and flat[nb] != 35:  # 35 == ord('#')
                if nb == target:
                    return nd
                d[nb] = nd
                dq.append(nb)
    return -1

def solve_stream(data: bytes) -> str:
    lines = data.splitlines()
    if not lines:
        return ""
    t = int(lines[0].split()[0])
    idx = 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        R, C = map(int, lines[idx].split()); idx += 1
        grid = []
        sr = sc = er = ec = -1
        for r in range(R):
            row = lines[idx].rstrip(b"\r"); idx += 1
            grid.append(row)
            s = row.find(b"S")
            if s >= 0:
                sr, sc = r, s
            e = row.find(b"E")
            if e >= 0:
                er, ec = r, e
        out.append(str(solve_one(grid, R, C, sr, sc, er, ec)))
    return "\n".join(out)

def main() -> None:
    if len(sys.argv) > 1:
        import os
        for cid in sys.argv[1:]:
            with open(f"/input/{cid}.in", "rb") as f:
                data = f.read()
            res = solve_stream(data)
            os.makedirs("/output", exist_ok=True)
            with open(f"/output/{cid}.out", "w") as f:
                f.write(res + ("\n" if res else ""))
    else:
        sys.stdout.write(solve_stream(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()

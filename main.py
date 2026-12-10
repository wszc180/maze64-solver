"""Batch shortest path through up to 64 grid mazes (4-directional BFS).

Modes:
  * contest harness: `python3 main.py <id> [<id> ...]` reads each
    /input/<id>.in and writes one line per maze to /output/<id>.out;
  * local testing: with no arguments, reads the same batch format from
    stdin and writes the answers to stdout.

Batch format: line 1 is T (1..64); each maze starts with `R C`
(2..120), then R rows of C characters: '.' open, '#' wall, 'S' start,
'E' exit.  Answer per maze: fewest steps from S to E, or -1.
"""

import sys
from array import array
from collections import deque

WALL = 35  # ord('#')


def bfs_steps(rows, nrows, ncols, start, goal):
    """BFS on a '#' padded flat grid; -1 when the goal is unreachable."""
    width = ncols + 2
    board = bytearray(b"#" * (width * (nrows + 2)))
    for r, row in enumerate(rows):
        board[(r + 1) * width + 1:(r + 1) * width + 1 + ncols] = row[:ncols]
    src = (start[0] + 1) * width + start[1] + 1
    dst = (goal[0] + 1) * width + goal[1] + 1
    if src == dst:
        return 0
    dist = array("i", [-1]) * (width * (nrows + 2))
    dist[src] = 0
    queue = deque([src])
    while queue:
        cur = queue.popleft()
        step = dist[cur] + 1
        for nxt in (cur - width, cur + width, cur - 1, cur + 1):
            if dist[nxt] < 0 and board[nxt] != WALL:
                if nxt == dst:
                    return step
                dist[nxt] = step
                queue.append(nxt)
    return -1


def solve_batch(data):
    """Parse one batch (bytes) and return the newline-joined answers."""
    lines = data.splitlines()
    if not lines:
        return ""
    total = int(lines[0].split()[0])
    pos = 1
    answers = []
    for _ in range(total):
        while pos < len(lines) and not lines[pos].strip():
            pos += 1
        rows_n, cols_n = map(int, lines[pos].split())
        pos += 1
        rows = []
        start = goal = None
        for r in range(rows_n):
            row = lines[pos].rstrip(b"\r")
            pos += 1
            rows.append(row)
            col = row.find(b"S")
            if col >= 0:
                start = (r, col)
            col = row.find(b"E")
            if col >= 0:
                goal = (r, col)
        if start is None or goal is None:
            answers.append("-1")  # no S or no E (incl. S overwritten by E)
        else:
            answers.append(str(bfs_steps(rows, rows_n, cols_n, start, goal)))
    return "\n".join(answers)


def main():
    if len(sys.argv) > 1:
        import os
        for case_id in sys.argv[1:]:
            with open(f"/input/{case_id}.in", "rb") as f:
                data = f.read()
            result = solve_batch(data)
            os.makedirs("/output", exist_ok=True)
            with open(f"/output/{case_id}.out", "w") as f:
                f.write(result + ("\n" if result else ""))
    else:
        sys.stdout.write(solve_batch(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

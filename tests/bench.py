# Regenerates the local benchmark: 64 random 120x120 mazes, 30% walls (seed 3).
# Usage: python3 tests/bench.py && time python3 main.py < tests/bench.in
import random
random.seed(3)
with open("tests/bench.in", "w") as f:
    f.write("64\n")
    for _ in range(64):
        R = C = 120
        f.write(f"{R} {C}\n")
        g = [["." if random.random() > 0.3 else "#" for _ in range(C)] for _ in range(R)]
        g[0][0] = "S"; g[R - 1][C - 1] = "E"
        for row in g:
            f.write("".join(row) + "\n")

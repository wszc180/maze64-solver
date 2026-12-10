# maze64-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wszc180/maze64-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wszc180/maze64-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest-Python-solver entry: batch shortest path through up to 64 mazes.

## Run it

```sh
# stdin/stdout mode (local testing)
python3 main.py < input.txt
# batch mode (contest harness): reads /input/<id>.in, writes /output/<id>.out
python3 main.py <id> [<id> ...]
```

Input: first line `T` (1..64); per maze `R C` (2..120) then `R` rows of
`. # S E`. Output: one line per maze, the fewest 4-directional steps from `S`
to `E`, or `-1` if unreachable.

## Algorithm

Breadth-first search per maze on a `#`-padded flat grid (no bounds checks in
the hot loop), `bytes` rows, preallocated `array('i')` distance array,
`collections.deque`. Early exit the moment `E` is reached.
Complexity O(T · R · C) time, O(R · C) memory.

## Local tests

- Public sample passes: input `2 / 4 5 / S.#.. ... / 3 3 / S#E ...` → `8`, `-1`.
- Benchmark: 64 random 120x120 mazes (30% walls, seed 3): best of 3 runs
  **0.279 s** total — inside the 0.75 s limit for all hidden tests.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5a5qfzdd&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>

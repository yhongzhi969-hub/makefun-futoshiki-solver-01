[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/yhongzhi969-hub/makefun-futoshiki-solver-01/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/yhongzhi969-hub/makefun-futoshiki-solver-01/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

# Futoshiki Blitz: Fastest Inequality Grid Solver

A fast Futoshiki solver in a single `main.py` (Python 3 standard library only). It reads a batch of puzzles — `T`, then per puzzle `N K`, the `N×N` grid (0 = empty), and `K` inequality clues `r1 c1 r2 c2` meaning `grid[r1][c1] < grid[r2][c2]` — and writes each solved Latin square, N lines of space-separated integers per puzzle.

## Algorithm

- **Backtracking with MRV branching**: at each step it picks the empty cell with the fewest remaining candidates (minimum-remaining-values), so forced cells are filled first and dead ends surface immediately.
- **Row/column bitmasks**: used values per row and column are kept as bitmasks, so a cell's candidate set is one AND-NOT operation.
- **Inequality-chain bounds**: the longest `<` chain ending/starting at each cell is precomputed by relaxation, giving every cell a static value window; placed neighbours tighten that window further, and the window is intersected with the row/column mask before branching.

## Run it

Grading mode reads `/input/<id>.in` and writes `/output/<id>.out`:

```sh
python3 main.py
```

Local check via stdin/stdout:

```sh
printf '1\n4 6\n0 0 0 0\n3 0 0 0\n4 0 0 0\n0 0 0 0\n0 0 0 1\n0 1 0 2\n0 2 0 3\n1 2 1 3\n2 3 2 2\n3 1 3 0\n' | python3 main.py
# 1 2 3 4
# 3 4 1 2
# 4 3 2 1
# 2 1 4 3
```

## License

MIT — see [LICENSE](LICENSE).

Entered on [make.fun](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989).

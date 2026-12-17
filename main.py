import os
import sys

sys.setrecursionlimit(10000)


def solve_one(n, grid, less):
    # less[a] = cells that must be greater than a; greater[a] = cells smaller than a
    less = [[] for _ in range(n * n)]
    greater = [[] for _ in range(n * n)]
    for r1, c1, r2, c2 in less_pairs:
        a, b = r1 * n + c1, r2 * n + c2
        less[a].append(b)
        greater[b].append(a)
    flat = [grid[r][c] for r in range(n) for c in range(n)]
    row_mask = [0] * n
    col_mask = [0] * n
    for i, v in enumerate(flat):
        if v:
            row_mask[i // n] |= 1 << v
            col_mask[i % n] |= 1 << v
    full = (1 << (n + 1)) - 2  # bits 1..n

    def candidates(i):
        r, c = divmod(i, n)
        avail = full & ~row_mask[r] & ~col_mask[c]
        # bounds from inequality neighbours already placed
        lo, hi = 1, n
        for j in greater[i]:
            if flat[j]:
                lo = max(lo, flat[j] + 1)
        for j in less[i]:
            if flat[j]:
                hi = min(hi, flat[j] - 1)
        # longest chain bounds
        lo = max(lo, chain_lo[i])
        hi = min(hi, n - chain_hi[i] + 1)
        mask = 0
        for v in range(lo, hi + 1):
            mask |= 1 << v
        return avail & mask

    # chain lengths: longest run of < ending / starting at each cell
    chain_lo = [1] * (n * n)
    chain_hi = [1] * (n * n)
    for _ in range(n * n):
        changed = False
        for a in range(n * n):
            for b in less[a]:
                if chain_lo[b] < chain_lo[a] + 1:
                    chain_lo[b] = chain_lo[a] + 1
                    changed = True
                if chain_hi[a] < chain_hi[b] + 1:
                    chain_hi[a] = chain_hi[b] + 1
                    changed = True
        if not changed:
            break

    def search(filled):
        if filled == n * n:
            return True
        best, best_mask, best_count = -1, 0, 99
        for i in range(n * n):
            if flat[i] == 0:
                mask = candidates(i)
                cnt = mask.bit_count()  # MRV: fewest candidates first
                if cnt == 0:
                    return False
                if cnt < best_count:
                    best, best_mask, best_count = i, mask, cnt
                    if cnt == 1:
                        break
        r, c = divmod(best, n)
        m = best_mask
        while m:
            bit = m & -m
            v = bit.bit_length() - 1
            flat[best] = v
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search(filled + 1):
                return True
            flat[best] = 0
            row_mask[r] &= ~bit
            col_mask[c] &= ~bit
            m &= m - 1
        return False

    search(sum(1 for v in flat if v))
    return [flat[r * n:(r + 1) * n] for r in range(n)]


less_pairs = []


def solve_text(text):
    global less_pairs
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        n, k = next(it), next(it)
        grid = [[next(it) for _ in range(n)] for _ in range(n)]
        less_pairs = [(next(it), next(it), next(it), next(it)) for _ in range(k)]
        solved = solve_one(n, grid, less_pairs)
        out.extend(" ".join(map(str, row)) for row in solved)
    return "\n".join(out) + "\n"


def main():
    in_dir, out_dir = "/input", "/output"
    if os.path.isdir(in_dir) and os.listdir(in_dir):
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                with open(os.path.join(in_dir, name)) as fh:
                    result = solve_text(fh.read())
                with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                    fh.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()

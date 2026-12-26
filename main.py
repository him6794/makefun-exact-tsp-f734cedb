# Exact TSP: Held-Karp DP over subsets of cities 1..n-1, precomputed mask
# member lists, symmetric distances. stdlib only.
import os, sys

INF = 1 << 62
_MEMBERS_CACHE = {}

def _members(m):
    """List of city numbers (1..m) whose bit is set in each mask 0..2**m-1."""
    mem = _MEMBERS_CACHE.get(m)
    if mem is None:
        size = 1 << m
        mem = [[] for _ in range(size)]
        for mask in range(1, size):
            lsb = mask & -mask
            mem[mask] = mem[mask ^ lsb] + [lsb.bit_length()]  # city = bit index + 1
        _MEMBERS_CACHE[m] = mem
    return mem

def tsp_min(d, n):
    """Exact minimum round-trip tour from city 0 (Held-Karp over cities 1..n-1)."""
    m = n - 1
    if m <= 0:
        return 0
    members = _members(m)
    full = (1 << m) - 1
    dp = [[INF] * n for _ in range(1 << m)]
    for j in range(1, n):
        dp[1 << (j - 1)][j] = d[0][j]
    for mask in range(1, 1 << m):
        row = dp[mask]
        rest = members[full ^ mask]
        if not rest:
            continue
        for i in members[mask]:
            c = row[i]
            if c == INF:
                continue
            di = d[i]
            for j in rest:
                nm = mask | (1 << (j - 1))
                v = c + di[j]
                if v < dp[nm][j]:
                    dp[nm][j] = v
    best = INF
    row = dp[full]
    for i in range(1, n):
        v = row[i] + d[i][0]
        if v < best:
            best = v
    return best

def solve_text(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]
        pos += 1
        d = []
        for _ in range(n):
            d.append(nums[pos:pos + n])
            pos += n
        out.append(str(tsp_min(d, n)))
    return "\n".join(out) + "\n"

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if not name.endswith(".in"):
                continue
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read().decode()
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(solve_text(data))
        return
    sys.stdout.write(solve_text(sys.stdin.read()))

if __name__ == "__main__":
    main()

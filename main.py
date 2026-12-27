# Exact TSP: Held-Karp DP over subsets (m = n-1 non-depot cities).
# _tables(m) precomputes, per mask, the submask members and the (next, mask|next)
# transitions, cached per m; tsp_min runs the DP over those tables.
import os, sys
INF = 1 << 62
_CACHE = {}
def _tables(m):
    t = _CACHE.get(m)
    if t is not None: return t
    size = 1 << m
    members = [[] for _ in range(size)]
    for mask in range(1, size):
        lsb = mask & -mask
        members[mask] = members[mask ^ lsb] + [lsb.bit_length()]
    full = size - 1
    trans = [[] for _ in range(size)]
    for mask in range(size):
        avail = []
        mm = ~mask & full
        while mm:
            lsb = mm & -mm
            avail.append((lsb.bit_length(), mask | lsb))
            mm ^= lsb
        trans[mask] = avail
    _CACHE[m] = (members, trans)
    return members, trans
def tsp_min(d, n):
    m = n - 1
    if m <= 0: return 0
    if m == 1: return d[0][1] + d[1][0]
    members, trans = _tables(m)
    full = (1 << m) - 1
    dp = [[INF] * n for _ in range(1 << m)]
    for j in range(1, n):
        dp[1 << (j - 1)][j] = d[0][j]
    cols = [[d[i][j] for i in range(n)] for j in range(n)]
    for mask in range(1, 1 << m):
        rest = trans[mask]
        if not rest: continue
        src = dp[mask]
        for j, nm in rest:
            dst = dp[nm]
            cj = cols[j]
            best_local = dst[j]
            for i in members[mask]:
                v = src[i] + cj[i]
                if v < best_local: best_local = v
            dst[j] = best_local
    best = INF
    for i in range(1, n):
        v = dp[full][i] + d[i][0]
        if v < best: best = v
    return best
def solve_text(data):
    nums = list(map(int, data.split()))
    if not nums: return ""
    t = nums[0]; pos = 1; out = []
    for _ in range(t):
        n = nums[pos]; pos += 1; d = []
        for _ in range(n):
            d.append(nums[pos:pos + n]); pos += n
        out.append(str(tsp_min(d, n)))
    return "\n".join(out) + "\n"
def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if not name.endswith(".in"): continue
            with open(os.path.join(in_dir, name), "rb") as fh: data = fh.read().decode()
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh: fh.write(solve_text(data))
        return
    sys.stdout.write(solve_text(sys.stdin.read()))
if __name__ == "__main__": main()

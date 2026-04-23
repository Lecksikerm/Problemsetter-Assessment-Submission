import sys


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    q = next(it)
    h = [0] + [next(it) for _ in range(n)]

    # Incorrect approach: computes number of suffix maxima in [l, r].
    out = []
    for _ in range(q):
        l = next(it)
        r = next(it)
        best = -1
        cnt = 0
        for i in range(r, l - 1, -1):
            if h[i] > best:
                best = h[i]
                cnt += 1
        out.append(str(cnt))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()

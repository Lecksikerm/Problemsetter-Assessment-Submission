import sys


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    q = next(it)
    h = [0] + [next(it) for _ in range(n)]

    # Incorrect approach: jumps only to immediate right tower if stronger.
    out = []
    for _ in range(q):
        l = next(it)
        r = next(it)
        cur = l
        ans = 1
        while cur + 1 <= r and h[cur + 1] > h[cur]:
            ans += 1
            cur += 1
        out.append(str(ans))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()

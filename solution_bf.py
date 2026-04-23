import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    it = iter(data)
    n = next(it)
    q = next(it)
    h = [0] + [next(it) for _ in range(n)]

    out = []
    for _ in range(q):
        l = next(it)
        r = next(it)

        cur = l
        ans = 1
        while True:
            nxt = 0
            for j in range(cur + 1, r + 1):
                if h[j] > h[cur]:
                    nxt = j
                    break
            if nxt == 0:
                break
            ans += 1
            cur = nxt

        out.append(str(ans))

    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()

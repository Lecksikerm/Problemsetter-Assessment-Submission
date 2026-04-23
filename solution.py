import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    it = iter(data)
    n = next(it)
    q = next(it)

    h = [0] + [next(it) for _ in range(n)]

    nxt = [0] * (n + 1)
    stack = []

    for i in range(n, 0, -1):
        while stack and h[stack[-1]] <= h[i]:
            stack.pop()
        nxt[i] = stack[-1] if stack else 0
        stack.append(i)

    log = (n + 1).bit_length()
    up = [[0] * (n + 1) for _ in range(log)]
    up[0] = nxt[:]

    for k in range(1, log):
        prev = up[k - 1]
        cur = up[k]
        for i in range(1, n + 1):
            mid = prev[i]
            cur[i] = prev[mid] if mid else 0

    out = []
    for _ in range(q):
        l = next(it)
        r = next(it)

        ans = 1
        cur = l

        for k in range(log - 1, -1, -1):
            to = up[k][cur]
            if to and to <= r:
                ans += 1 << k
                cur = to

        out.append(str(ans))

    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()

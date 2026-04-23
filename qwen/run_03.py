import sys


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    q = next(it)
    h = [0] + [next(it) for _ in range(n)]

    # Incorrect approach: uses >= as "stronger", which violates strict definition.
    nxt = [0] * (n + 1)
    stack = []
    for i in range(n, 0, -1):
        while stack and h[stack[-1]] < h[i]:
            stack.pop()
        nxt[i] = stack[-1] if stack else 0
        stack.append(i)

    out = []
    for _ in range(q):
        l = next(it)
        r = next(it)
        cur = l
        ans = 1
        while nxt[cur] and nxt[cur] <= r:
            cur = nxt[cur]
            ans += 1
        out.append(str(ans))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()

# Efficient Solution

Let `nxt[i]` be the first index `j > i` with `h[j] > h[i]` (or `0` if none).

For each query `[l, r]`, we need the number of indices in:

`l, nxt[l], nxt[nxt[l]], ...`

while the current index stays `<= r`.

So this is a pointer-jumping query.

## 1) Build `nxt` in O(n)

Scan from right to left with a decreasing monotonic stack of indices by strength:

- While stack top has `h[top] <= h[i]`, pop.
- Then `nxt[i]` is stack top (if stack non-empty), else `0`.
- Push `i`.

This guarantees the nearest strictly greater element on the right.

## 2) Binary lifting table

Define:

- `up[k][i]` = index reached after `2^k` jumps from `i` along `nxt`.
- If path ends early, value is `0`.

Transition:

- `up[0][i] = nxt[i]`
- `up[k][i] = up[k-1][ up[k-1][i] ]`

Space/time: `O(n log n)`.

## 3) Answer a query in O(log n)

Start:

- `cur = l`
- `ans = 1` (tower `l` itself is always visited)

Try jump lengths from large to small (`k = LOG-1 ... 0`):

- `to = up[k][cur]`
- if `to != 0` and `to <= r`, we can make `2^k` jumps safely:
  - `ans += 2^k`
  - `cur = to`

This greedy lifting is standard and correct because bigger valid jump blocks can be taken first.

## Correctness sketch

1. `nxt[i]` is exactly one-step transition by definition (monotonic stack computes nearest strictly greater right index).
2. `up[k][i]` correctly represents `2^k` transitions by DP doubling.
3. For a fixed query, we need maximum number of transitions that keep position `<= r`.
4. Greedy from high powers to low powers yields the largest possible number of transitions, because all jumps are along a single deterministic path.
5. Final answer equals number of visited towers = `1 + (#successful transitions)`.

Hence answers are correct.

## Complexity

- Preprocessing: `O(n log n)`
- Each query: `O(log n)`
- Total: `O((n + q) log n)`
- Memory: `O(n log n)`

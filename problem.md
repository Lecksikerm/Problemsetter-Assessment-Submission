# Relay Chain in a Window

You are given an array `h` of length `n`, where `h[i]` is the strength of tower `i`.

For every index `i`, define:

- `next(i)` = the smallest index `j > i` such that `h[j] > h[i]`.
- If no such `j` exists, then `next(i) = 0`.

For a query `[l, r]`, a signal starts at tower `l` and moves as follows:

1. The current tower is counted as visited.
2. If `next(current)` is non-zero and `next(current) <= r`, move to `next(current)`.
3. Otherwise, stop.

For each query, output how many towers are visited.

## Input

- The first line contains two integers `n` and `q` (`1 <= n, q <= 2 * 10^5`).
- The second line contains `n` integers `h[1], h[2], ..., h[n]` (`1 <= h[i] <= 10^9`).
- Each of the next `q` lines contains two integers `l` and `r` (`1 <= l <= r <= n`).

## Output

Print `q` lines. The `k`-th line should contain the answer for the `k`-th query.

## Notes

- Strength values are not required to be distinct.
- The relation uses strict inequality (`>`), not `>=`.

## Example

Input:
```
5 4
3 1 4 2 5
1 5
2 4
4 5
3 3
```

Output:
```
3
2
2
1
```

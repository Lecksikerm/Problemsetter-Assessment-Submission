# Idea Development Log

## Initial concept

I wanted a query problem where each query induces a deterministic jump path over indices, but the path depends on array values in a non-local way. The first sketch used "jump to any stronger tower in range," but that gave too much freedom and unclear optimization targets.

## First rejected variant

I tried "jump to the strongest tower on the right inside `[l, r]`." This collapsed into sparse-table RMQ and was too easy for Div1/Div2.

## Second rejected variant

I considered "jump to first tower with value at least `h[i] + k`," with per-query `k`. That required heavy offline processing and became awkward to explain cleanly in contest format.

## Final formulation rationale

I fixed a global pointer per index:

- `next(i)` = first strictly stronger tower to the right.

Then each query `[l, r]` asks for path length when repeatedly applying that pointer, stopping once the jump exits the window.

Why this works well:

1. **Interesting structure**: `next(i)` creates a directed forest over indices.
2. **Efficient preprocessing**: `next(i)` is computed in linear time via a monotonic stack.
3. **Non-trivial queries**: each query becomes "how many pointer jumps stay `<= r`", naturally solved with binary lifting in `O(log n)`.
4. **Clear edge behavior**: equal strengths do not count as stronger, which makes strict comparison important and testable.

This balance gives a solid Div1/Div2-style data-structure problem: simple statement, fast implementation, and easy-to-miss pitfalls.

## Search-proof sanity check

A web sanity check on key phrases (next-greater definition + interval jump-count behavior) returns standard NGE tutorials/problems, but no identical statement combining:

- deterministic relay path from `l` through repeated first strictly greater right index,
- per-query boundary stop at `r`,
- and required path length output.

So this formulation appears distinct from common catalogued tasks.

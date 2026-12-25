# skyline-query-sweep

A skyline query - built entirely from scratch - finds every point
in a set that is "non-dominated": no other point is at least as
good on every dimension and strictly better on at least one (lower
values assumed better everywhere). This is the Pareto frontier of
the point set, computed via a sweep that keeps the candidate
comparisons far smaller than a naive all-pairs scan.

## Decisions worth knowing

- **Points are sorted by their coordinates before the sweep
  begins**, rather than comparing every point against every other
  point in arbitrary order: a point can only be dominated by
  another point that is at least as good on every dimension
  including the first, so processing in increasing order of the
  first coordinate guarantees every possible dominator has already
  been swept.
- **The running skyline is filtered, not only appended to**: a
  current skyline member can stop belonging there the moment a new
  point dominates it on the other dimensions, so each new point
  must remove any skyline member it dominates, or the frontier
  would accumulate stale points.
- **Dominance requires "at least as good everywhere AND strictly
  better somewhere"**, not just "at least as good everywhere":
  without the strict-improvement requirement, two identical points
  would dominate each other symmetrically and both get incorrectly
  discarded.

## Usage

```python
from skyline_query_sweep import skyline

# price, wait_time - lower is better on both
skyline([(25, 10), (15, 30), (40, 5), (30, 20)])
# [(25, 10), (15, 30), (40, 5)]  -- (30, 20) is dominated by (25, 10)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo choosing restaurants by
price and wait time.

- `test_matches_a_brute_force_dominance_scan_across_many_random_point_sets`
  is the strongest available correctness check: cross-checked
  against an O(n^2) brute-force reference across 60 random point
  sets of varying size and dimensionality (2 to 4 dimensions).
- `test_a_hand_reasoned_hotel_example` and
  `test_an_anti_chain_keeps_every_point` verify specific hand-worked
  cases independently of the implementation's own logic.

## Known limitations

- Assumes "lower is better" on every dimension uniformly; a mixed
  objective (maximize one dimension, minimize another) requires the
  caller to negate the relevant coordinates before calling.
- The sweep as implemented is `O(n^2)` in the worst case (the
  running skyline can itself grow large before being pruned), not
  the optimal `O(n log n)` specialized to exactly two dimensions.

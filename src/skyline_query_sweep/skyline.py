"""A skyline query - built from scratch - finds every point in a
set that is "non-dominated": no other point is at least as good on
every dimension and strictly better on at least one (lower values
assumed better on every dimension, the standard convention). This
is the Pareto frontier of the point set. It's computed here via a
sweep: sorting points by their first coordinate turns "which earlier
points could possibly dominate this one" into a much smaller
candidate set than comparing every point against every other point
blindly.

## Why points are sorted by their first coordinate before the
sweep begins, rather than comparing every point against every
other point in whatever order they were given

A point `p` can only be dominated by another point `q` if `q` is at
least as good as `p` on *every* dimension, including the first one
- so if points are processed in increasing order of their first
coordinate, any point that could possibly dominate the current one
has *already* been processed (its first coordinate is <= the
current point's). Sorting first is what turns "is this point
dominated by anything in the whole set" into "is this point
dominated by anything already in the running skyline so far",
letting the sweep maintain a running frontier rather than needing to
repeatedly re-scan the entire point set for each point.

## Why the running skyline is maintained as a filtered list -
removing any skyline point that the newly-added point dominates -
rather than only ever appending to it

A point that's currently part of the skyline can stop belonging
there the moment a new point arrives that dominates it (a new point
with a smaller-or-equal first coordinate obviously can't dominate it
by the sweep order, but a later point can still dominate an earlier
skyline member on the *other* dimensions). If the skyline were only
appended to, it would accumulate points that are no longer part of
the true Pareto frontier, corrupting both the final answer and the
domination checks for every subsequent point compared against it.

## Why a strict dominance check requires "at least as good on every
dimension, AND strictly better on at least one dimension", rather
than just "at least as good on every dimension"

Two points that are identical on every dimension, or differ in a way
where neither is uniformly at least as good, must both remain on the
skyline - the Pareto frontier concept specifically includes every
point that *no other point improves upon in every way*. Dropping the
"strictly better on at least one" requirement would make two
identical points dominate each other symmetrically (since each is
"at least as good" as the other everywhere), incorrectly discarding
both, when in fact neither should be removed by the other.
"""

from __future__ import annotations

__all__ = ["skyline"]


def _dominates(a, b):
    """True if point `a` dominates point `b`: at least as good on
    every dimension, and strictly better on at least one
    (lower is better, the standard convention)."""
    at_least_as_good_everywhere = all(a[i] <= b[i] for i in range(len(a)))
    strictly_better_somewhere = any(a[i] < b[i] for i in range(len(a)))
    return at_least_as_good_everywhere and strictly_better_somewhere


def skyline(points):
    """Returns the skyline (Pareto frontier) of `points`: every
    point not dominated by any other point in the set. Each point
    is a tuple/list of numbers, all of the same length; lower
    values are assumed better on every dimension. Order of the
    result is not guaranteed to match the input order."""
    if not points:
        return []

    sorted_points = sorted(points, key=lambda p: tuple(p))

    current_skyline = []
    for point in sorted_points:
        dominated = any(_dominates(existing, point) for existing in current_skyline)
        if dominated:
            continue
        current_skyline = [existing for existing in current_skyline if not _dominates(point, existing)]
        current_skyline.append(point)

    return current_skyline

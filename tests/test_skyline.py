import random

from skyline_query_sweep import skyline


def _dominates(a, b):
    return all(a[i] <= b[i] for i in range(len(a))) and any(a[i] < b[i] for i in range(len(a)))


def _brute_force_skyline(points):
    return [p for p in points if not any(_dominates(q, p) for q in points if q != p)]


class TestSkylineQuery:
    def test_a_hand_reasoned_hotel_example(self):
        """price, distance-to-beach: lower is better on both. Hand-reasoned:
        (2,2) dominates (3,4), (2,5) and (4,2); (1,7) and (5,1) are
        each the best on one dimension and not dominated by anything."""
        hotels = [(3, 4), (1, 7), (4, 2), (2, 5), (5, 1), (2, 2)]
        assert sorted(skyline(hotels)) == sorted([(1, 7), (5, 1), (2, 2)])

    def test_empty_and_single_point(self):
        assert skyline([]) == []
        assert skyline([(5, 5)]) == [(5, 5)]

    def test_identical_points_all_remain_since_none_is_strictly_better(self):
        points = [(1, 1), (1, 1), (1, 1)]
        assert sorted(skyline(points)) == sorted(points)

    def test_a_strictly_dominated_chain_leaves_only_the_best_point(self):
        points = [(1, 1), (2, 2), (3, 3), (4, 4)]
        assert skyline(points) == [(1, 1)]

    def test_an_anti_chain_keeps_every_point(self):
        """Each point is better on exactly one dimension and worse
        on the other, so none dominates another."""
        points = [(1, 4), (2, 3), (3, 2), (4, 1)]
        assert sorted(skyline(points)) == sorted(points)

    def test_matches_a_brute_force_dominance_scan_across_many_random_point_sets(self):
        """The strongest available correctness check: cross-checked
        against an O(n^2) brute-force reference across 60 random
        point sets of varying size and dimensionality."""
        random.seed(13)
        for _ in range(60):
            n = random.randint(1, 30)
            dims = random.randint(2, 4)
            points = [tuple(random.randint(0, 10) for _ in range(dims)) for _ in range(n)]
            assert sorted(skyline(points)) == sorted(_brute_force_skyline(points)), points

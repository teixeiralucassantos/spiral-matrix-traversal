import random

from spiral_matrix_traversal import generate_spiral_matrix, spiral_order


def _brute_force_spiral(matrix):
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    visited = [[False] * cols for _ in range(rows)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    r = c = d = 0
    result = []
    for _ in range(rows * cols):
        result.append(matrix[r][c])
        visited[r][c] = True
        nr, nc = r + directions[d][0], c + directions[d][1]
        if not (0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]):
            d = (d + 1) % 4
            nr, nc = r + directions[d][0], c + directions[d][1]
        r, c = nr, nc
    return result


class TestKnownExamples:
    def test_a_classic_3x3_matrix(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        assert spiral_order(matrix) == [1, 2, 3, 6, 9, 8, 7, 4, 5]

    def test_a_non_square_matrix(self):
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        assert spiral_order(matrix) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

    def test_an_empty_matrix(self):
        assert spiral_order([]) == []
        assert spiral_order([[]]) == []

    def test_a_single_row(self):
        assert spiral_order([[1, 2, 3]]) == [1, 2, 3]

    def test_a_single_column(self):
        assert spiral_order([[1], [2], [3]]) == [1, 2, 3]


class TestGenerateSpiralMatrix:
    def test_a_classic_3x3_spiral(self):
        assert generate_spiral_matrix(3, 3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]

    def test_generated_then_traversed_gives_the_natural_sequence(self):
        """generate_spiral_matrix and spiral_order are inverse
        operations: reading the generated matrix back in spiral
        order must reproduce the 1..n sequence it was filled with
        in the first place."""
        matrix = generate_spiral_matrix(4, 5)
        assert spiral_order(matrix) == list(range(1, 21))


class TestRandomStressAgainstBruteForce:
    def test_many_random_matrices_match_a_direction_turning_reference(self):
        """The core correctness property: the shrinking-boundary
        traversal must match an independently implemented
        direction-turning walk (move forward, turn right whenever
        blocked or already visited) - confirming the four boundary
        indices shrink at exactly the right points to avoid
        re-visiting or skipping any cell."""
        rng = random.Random(1)
        for _ in range(100):
            rows, cols = rng.randint(1, 6), rng.randint(1, 6)
            matrix = [[rng.randint(0, 99) for _ in range(cols)] for _ in range(rows)]
            assert spiral_order(matrix) == _brute_force_spiral(matrix)

    def test_generate_then_traverse_round_trips_for_many_shapes(self):
        rng = random.Random(2)
        for _ in range(50):
            rows, cols = rng.randint(1, 6), rng.randint(1, 6)
            generated = generate_spiral_matrix(rows, cols)
            assert spiral_order(generated) == list(range(1, rows * cols + 1))

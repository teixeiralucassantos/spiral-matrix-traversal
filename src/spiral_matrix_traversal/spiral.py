"""Spiral traversal of a (possibly non-square) matrix, built from
scratch via shrinking boundaries: visits every element in spiral
order (right across the top row, down the right column, left
across the bottom row, up the left column, then shrink inward and
repeat) - and, as the inverse operation, fills a new matrix with
1..rows*cols in that same spiral order."""

from __future__ import annotations

__all__ = ["spiral_order", "generate_spiral_matrix"]


def spiral_order(matrix: list[list]) -> list:
    """Returns every element of `matrix` in spiral order.

    Four boundary indices - top, bottom, left, right - shrink
    inward after each of the four edges is walked: the top row is
    read left to right, then `top` moves down past it; the right
    column top to bottom, then `right` moves left past it; and so
    on. A final check before the "bottom row" and "left column"
    passes (whether `top <= bottom` and `left <= right` still
    hold) is what avoids re-visiting a row or column already
    consumed by an earlier pass when the matrix has only one
    remaining row or column left in the current ring.
    """
    if not matrix or not matrix[0]:
        return []

    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result


def generate_spiral_matrix(rows: int, cols: int) -> list[list[int]]:
    """Builds a new `rows` x `cols` matrix filled with 1..rows*cols
    in spiral order - the inverse operation of `spiral_order`,
    using the same shrinking-boundary walk but writing values
    instead of reading them."""
    matrix = [[0] * cols for _ in range(rows)]
    top, bottom = 0, rows - 1
    left, right = 0, cols - 1
    value = 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            matrix[top][col] = value
            value += 1
        top += 1

        for row in range(top, bottom + 1):
            matrix[row][right] = value
            value += 1
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = value
                value += 1
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = value
                value += 1
            left += 1

    return matrix

import math

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        bound = (n - 1)

        def transform(q1):
            y1, x1 = q1

            q2 = x1, bound - y1
            y2, x2 = q2

            q3 = x2, bound - y2
            y3, x3 = q3

            q4 = x3, bound - y3
            y4, x4 = q4

            matrix[y2][x2], matrix[y3][x3], matrix[y4][x4], matrix[y1][x1] = (
                matrix[y1][x1], matrix[y2][x2], matrix[y3][x3], matrix[y4][x4]
            )

        class_sides = n // 2
        for y in range(class_sides):
            for x in range(class_sides):
                transform((y, x))
        
        if n % 2:
            for i in range(class_sides):
                transform((i, class_sides))

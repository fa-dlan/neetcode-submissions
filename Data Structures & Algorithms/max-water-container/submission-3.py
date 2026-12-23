class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        out = 0

        if heights[left] < heights[right]:
            prev = "left"
        else:
            prev = "right"

        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            out = max(out, width * height)

            if prev == "left" and heights[left] >= heights[right]:
                prev = "right"
            elif prev == "right" and heights[left] <= heights[right]:
                prev = "left"

            if prev == "left":
                left += 1
            else:
                right -= 1

        return out
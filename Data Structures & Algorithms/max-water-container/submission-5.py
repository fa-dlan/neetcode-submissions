class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        out = 0

        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            out = max(out, width * height)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return out
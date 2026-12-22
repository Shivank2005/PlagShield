 # fast path\n
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right_ptr = len(height) - 1
        ret = 0
        while left < right_ptr:
            width = right_ptr - left
            min_h = min(height[left], height[right_ptr])
            ret = max(ret, width * min_h)
            if height[left] < height[right_ptr]:
                left += 1
            else:
                right_ptr -= 1
        return ret

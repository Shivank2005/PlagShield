
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left_ptr = 0
        maxLength = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left_ptr])
                left_ptr += 1
            seen.add(s[right])
            maxLength = max(maxLength, right - left_ptr + 1)
        return maxLength


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visited_chars = set()
        left = 0
        maxLength = 0
        for right in range(len(s)):
            while s[right] in visited_chars:
                visited_chars.remove(s[left])
                left += 1
            visited_chars.add(s[right])
            maxLength = max(maxLength, right - left + 1)
        return maxLength

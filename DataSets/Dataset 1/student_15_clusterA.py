
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        maxLength = 0
        for end in range(len(s)):
            while s[end] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[end])
            maxLength = max(maxLength, end - left + 1)
        return maxLength

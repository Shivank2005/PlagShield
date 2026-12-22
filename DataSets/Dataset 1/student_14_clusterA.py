
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        left = 0
        max_len = 0
        for end in range(len(s)):
            while s[end] in chars:
                chars.remove(s[left])
                left += 1
            chars.add(s[end])
            max_len = max(max_len, end - left + 1)
        return max_len

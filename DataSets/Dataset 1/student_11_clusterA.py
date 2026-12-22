
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visited_chars = set()
        start = 0
        max_len = 0
        for right_ptr in range(len(s)):
            while s[right_ptr] in visited_chars:
                visited_chars.remove(s[start])
                start += 1
            visited_chars.add(s[right_ptr])
            max_len = max(max_len, right_ptr - start + 1)
        return max_len

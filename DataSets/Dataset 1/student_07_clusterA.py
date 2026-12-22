
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = 0
        max_len = 0
        for end in range(len(s)):
            while s[end] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[end])
            max_len = max(max_len, end - left + 1)
        return max_len

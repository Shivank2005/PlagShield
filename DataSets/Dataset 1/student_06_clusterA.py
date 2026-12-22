 # added logic\n
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        l = 0
        maximum_length = 0
        for right in range(len(s)):
            while s[right] in chars:
                chars.remove(s[l])
                l += 1
            chars.add(s[right])
            maximum_length = max(maximum_length, right - l + 1)
        return maximum_length

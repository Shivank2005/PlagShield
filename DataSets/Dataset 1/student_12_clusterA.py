 # added logic\n
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        start = 0
        maximum_length = 0
        for end in range(len(s)):
            while s[end] in char_set:
                char_set.remove(s[start])
                start += 1
            char_set.add(s[end])
            maximum_length = max(maximum_length, end - start + 1)
        return maximum_length

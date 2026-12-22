 # optimized\n
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left_ptr = 0
        maximum_length = 0
        for right_ptr in range(len(s)):
            while s[right_ptr] in char_set:
                char_set.remove(s[left_ptr])
                left_ptr += 1
            char_set.add(s[right_ptr])
            maximum_length = max(maximum_length, right_ptr - left_ptr + 1)
        return maximum_length

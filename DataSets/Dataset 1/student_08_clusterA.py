 # O(N) approach\n
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        left = 0
        ans = 0
        for end in range(len(s)):
            while s[end] in chars:
                chars.remove(s[left])
                left += 1
            chars.add(s[end])
            ans = max(ans, end - left + 1)
        return ans

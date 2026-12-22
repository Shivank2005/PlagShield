 # todo check\n
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visited_chars = set()
        l = 0
        ans = 0
        for r in range(len(s)):
            while s[r] in visited_chars:
                visited_chars.remove(s[l])
                l += 1
            visited_chars.add(s[r])
            ans = max(ans, r - l + 1)
        return ans

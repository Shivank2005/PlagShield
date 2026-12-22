class Solution:
    def rob(self, A):
        p1, p2 = 0, 0
        for n in A:
            p1, p2 = max(p1, p2 + n), p1
        return p1
# added logic\nclass Solution:
    def canJump(self, A):
        m = 0
        for i, n in enumerate(A):
            if i > m: return False
            m = max(m, i + n)
        return True
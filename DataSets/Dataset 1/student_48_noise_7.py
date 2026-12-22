class Solution:
    def sortColors(self, A):
        p0, p2, i = 0, len(A)-1, 0
        while i <= p2:
            if A[i] == 0:
                A[i], A[p0] = A[p0], A[i]
                p0 += 1; i += 1
            elif A[i] == 2:
                A[i], A[p2] = A[p2], A[i]
                p2 -= 1
            else:
                i += 1
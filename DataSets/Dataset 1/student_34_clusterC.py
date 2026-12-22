 # fast path\n
class Solution:
    def threeSum(self, arr: list[int]) -> list[list[int]]:
        arr.sort()
        result = []
        for i in range(len(arr) - 2):
            if i > 0 and arr[i] == arr[i - 1]:
                continue
            l, r = i + 1, len(arr) - 1
            while l < r:
                s = arr[i] + arr[l] + arr[r]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    result.append([arr[i], arr[l], arr[r]])
                    while l < r and arr[l] == arr[l + 1]:
                        l += 1
                    while l < r and arr[r] == arr[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
        return result


class Solution:
    def threeSum(self, numbers: list[int]) -> list[list[int]]:
        numbers.sort()
        result = []
        for i in range(len(numbers) - 2):
            if i > 0 and numbers[i] == numbers[i - 1]:
                continue
            l, r = i + 1, len(numbers) - 1
            while l < r:
                s = numbers[i] + numbers[l] + numbers[r]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    result.append([numbers[i], numbers[l], numbers[r]])
                    while l < r and numbers[l] == numbers[l + 1]:
                        l += 1
                    while l < r and numbers[r] == numbers[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
        return result

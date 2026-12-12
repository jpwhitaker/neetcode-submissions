class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        current = best = 0

        for num in nums:
            if num == 1:
                current += 1
                best = max(current, best)
            else:
                current = 0

        return best
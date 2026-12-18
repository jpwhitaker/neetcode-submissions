class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_consecutive = 0
        consecutive_ones = 0

        for num in nums:
            if num == 1:
                consecutive_ones += 1
            else:
                max_consecutive = max(max_consecutive, consecutive_ones)
                consecutive_ones = 0
        return max(max_consecutive, consecutive_ones)
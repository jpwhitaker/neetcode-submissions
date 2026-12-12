class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        consecutive = 0
        max_consecutive = 0

        for num in nums:
            if num == 1:
                consecutive += 1
            
            if consecutive > max_consecutive:
                max_consecutive = consecutive
            
            if num == 0:
                consecutive = 0

        return max_consecutive
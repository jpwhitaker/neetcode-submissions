class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        read = 0
        ans = [0] * (len(nums) * 2)
        for i in range((len(nums) * 2)):
            if i < len(nums):
                ans[i] = nums[i]
            else:
                ans[i] = nums[read]
                read += 1
        return ans
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        comparison_set = set()

        for num in nums:
            comparison_set.add(num)
        
        return len(comparison_set) != len(nums)
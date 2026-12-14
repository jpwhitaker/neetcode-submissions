class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0

        for i, num in enumerate(nums):
            if num != val:
                nums[write] = nums[i] 
                write += 1
        
        return write

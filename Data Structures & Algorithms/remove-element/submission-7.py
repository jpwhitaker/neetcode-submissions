class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0

        for read in nums:
            if read != val:
                nums[write] = read
                write += 1
            
        return write
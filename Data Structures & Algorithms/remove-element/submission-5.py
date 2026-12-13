class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #	[0,1,2,2,3,0,4,2]
        # read is current value
        #write is last place where we want to put valid reads
        read = write = 0

        for index, num in enumerate(nums):
            read = nums[index]
            #if read is valid place it at write, increment write
            if read != val:
                nums[write] = read
                write += 1

            #if read is not valid, dont write it, dont increment write
        return write
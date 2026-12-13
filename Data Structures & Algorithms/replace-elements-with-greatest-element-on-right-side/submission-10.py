class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr) -1 ):
            larger = -1
            
            for comparison_num in arr[i+1:]:
                larger = max(larger, comparison_num)
            
            arr[i] = larger

        arr[-1] = -1
        return arr
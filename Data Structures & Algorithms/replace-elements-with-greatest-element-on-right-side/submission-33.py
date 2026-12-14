class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i, num in enumerate(arr):
            largest = -1

            for comparison in arr[i+1:]:
                largest = max(largest, comparison)
            
            arr[i] = largest
        
        arr[-1] = -1

        return arr
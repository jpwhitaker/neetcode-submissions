class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i, num in enumerate(arr):
            largest = -1

            for comparison in arr[i+1:]:
                if comparison > largest:
                    largest = comparison
            
            arr[i] = largest

        return arr
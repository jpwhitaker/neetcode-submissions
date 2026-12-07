import heapq
from typing import List


def get_min_element(arr: List[int]) -> int:
    smallest = None
    smallest = heapq.nsmallest(1, arr)[0]
    return smallest


def get_min_4_elements(arr: List[int]) -> List[int]:
    # Return elements in *increasing* order
    return heapq.nsmallest(4, arr)


def get_min_2_elements(arr: List[int]) -> List[int]:
    min_two = []
    min_two_decreasing = []
    ret_arry = []
    min_two = heapq.nsmallest(2, arr)

    for num in min_two:
        pair = (-num, num)
        heapq.heappush(min_two_decreasing, pair)
    
    while min_two_decreasing:
        ret_arry.insert(0, min_two_decreasing.pop()[1])

    return ret_arry


# do not modify below this line
print(get_min_element([1, 2, 3]))
print(get_min_element([3, 2, 1, 4, 6, 2]))
print(get_min_element([1, 9, 7, 3, 2, 1, 4, 6, 2]))

print(get_min_4_elements([1, 9, 7, 3, 2, 1, 4, 6, 2]))
print(get_min_4_elements([1, 9, 7, 2, 1, 3, 2, 1, 4, 6, 2, 1]))
print(get_min_4_elements([1, 9, 7, 2, 3, 2, 4, 6, 2]))

print(get_min_2_elements([1, 9, 7, 3, 2, 1, 4, 6, 2]))
print(get_min_2_elements([1, 9, 7, 2, 1, 3, 2, 1, 4, 6, 2, 1]))
print(get_min_2_elements([1, 9, 7, 2, 3, 2, 4, 6, 2]))


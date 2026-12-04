import heapq
from typing import List


def heap_pop(heap: List[int]) -> List[int]:
    item_array = []
    while heap:
        item_array.append(heapq.heappop(heap))
    return item_array



# do not modify below this line
print(heap_pop([1, 2, 3]))
print(heap_pop([1, 3, 2]))
print(heap_pop([6, 7, 8, 12, 9, 10]))

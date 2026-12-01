from typing import List


def create_list_of_odds(n: int) -> List[int]:
    all_nums = [i for i in range(n+1)]

    odd_nums = [i for i in all_nums if i % 2 == 1]

    return odd_nums


# do not modify below this line
print(create_list_of_odds(1))
print(create_list_of_odds(5))
print(create_list_of_odds(6))
print(create_list_of_odds(10))

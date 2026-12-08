def search_in_2d_array(arr: list[list[int]], target: int) -> list[int]:
    for i in range(0, len(arr)):
        for j in range(0, len(arr[i])):
            if (arr[i][j] == target):
                return [i, j]


def find_max_in_2d_array(arr: list[list[int]]) -> int:

    max = float('-inf')

    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] >max :
                max=arr[i][j]

    return max

def find_min_in_2d_array(arr: list[list[int]]) -> int:

    min = float('inf')

    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] < min :
                min=arr[i][j]

    return min


if __name__ == "__main__":
    arr = [

        [33, 44, 55],
        [22, 99, 66],
        [2, 3, 4, 5, 6]
    ]

    target = 99
    print(search_in_2d_array(arr, target))
    print(find_max_in_2d_array(arr))
    print(find_min_in_2d_array(arr))

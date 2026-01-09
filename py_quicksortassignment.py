def quick_sort(arr):
    steps = 0

    def sort(arr):
        nonlocal steps
        if len(arr) <= 1:
            return arr

        pivot = arr[len(arr) // 2]
        left, middle, right = [], [], []

        for x in arr:
            steps += 1
            if x < pivot:
                left.append(x)
            elif x > pivot:
                right.append(x)
            else:
                middle.append(x)

        return sort(left) + middle + sort(right)

    sorted_arr = sort(arr)
    return sorted_arr, steps


arr = [5, 8, 16, 10, 3, 1, 4]
sorted_arr, steps = quick_sort(arr)
print("Quick Sort:", sorted_arr)
print("Steps:", steps)
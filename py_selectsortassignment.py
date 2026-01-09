def selection_sort(arr):
    steps = 0
    n = len(arr)

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            steps += 1              # comparison
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            steps += 1              # swap

    return steps


arr = [5, 8, 16, 10, 3, 1, 4]
steps = selection_sort(arr)
print("Selection Sort:", arr)
print("Steps:", steps)
def bubble_sort(arr):
    steps = 0
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            steps += 1              # comparison
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                steps += 1          # swap

    return steps


arr = [5, 8, 16, 10, 3, 1, 4]
steps = bubble_sort(arr)
print("Bubble Sort:", arr)
print("Steps:", steps)
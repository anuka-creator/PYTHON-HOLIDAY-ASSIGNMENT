def insertion_sort(arr):
    steps = 0
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        steps += 1

        j = i - 1
        steps += 1

        while j >= 0 and arr[j] > key:
            steps += 1              # comparison
            arr[j + 1] = arr[j]
            steps += 1              # shift
            j -= 1

        arr[j + 1] = key
        steps += 1

    return steps


arr = [5, 8, 16, 10, 3, 1, 4]
steps = insertion_sort(arr)
print("Insertion Sort:", arr)
print("Steps:", steps)
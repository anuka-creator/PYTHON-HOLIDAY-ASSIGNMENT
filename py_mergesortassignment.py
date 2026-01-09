def merge_sort(arr):
    steps = 0

    def merge(left, right):
        nonlocal steps
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            steps += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def divide(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = divide(arr[:mid])
        right = divide(arr[mid:])
        return merge(left, right)

    sorted_arr = divide(arr)
    return sorted_arr, steps


arr = [5, 8, 16, 10, 3, 1, 4]
sorted_arr, steps = merge_sort(arr)
print("Merge Sort:", sorted_arr)
print("Steps:", steps)
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]  # Choose the middle element as pivot
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sort left and right, then combine
    return quick_sort(left) + middle + quick_sort(right)


sample_list = [10, 7, 8, 9, 1, 5]
print("Original list:", sample_list)
sorted_list = quick_sort(sample_list)
print("Sorted list:  ", sorted_list)
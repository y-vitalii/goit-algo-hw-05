def binary_search_upper_bound(arr, x):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2
        mid_val = arr[mid]

        if mid_val >= x:
            upper_bound = mid_val
            high = mid - 1
        else:
            low = mid + 1

    return iterations, upper_bound


arr = [14.2, 34.55, 35.0, 47.7]

print(binary_search_upper_bound(arr, 4.0)) 
print(binary_search_upper_bound(arr, 35)) 
print(binary_search_upper_bound(arr, 48.5))
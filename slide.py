# fixed slide window 
def max_subarray_sum(arr, k):
    if len(arr) < k or k <= 0:
        return 0
    
    current_sum = 0
    # initialize the first window 
    for i in range(k):
        current_sum += arr[i]
    max_sum = current_sum

    # slide the window 

    left = 0
    right = k

    while right < len(arr):
        current_sum += arr[right] - arr[left]
        max_sum = max(max_sum, current_sum)
        left += 1
        right += 1
    return max_sum


# example usage

arr = [2, 1, 5, 1, 3, 2]
k = 3
result = max_subarray_sum(arr, k)
print(f"The maximum sum of a subarray of size {k} is: {result}")
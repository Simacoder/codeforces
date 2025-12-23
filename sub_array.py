# maxing subarray sum using kadane's algorithm
# with k being the length of the array


def subarray_sum(arr, k):
    if not arr:
        return 0    
    

    max_current = max_global = arr[0]

    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        max_global = max(max_global, max_current)
        
    return max_global

# example usage
# 
if __name__ == "__main__":
    arr = [-2,1,-3,4,-1,2,1,-5,4]
    k = len(arr)
    print(subarray_sum(arr, k))  # Output: 6
    arr = [1]
    k = len(arr)
    print(subarray_sum(arr, k))  # Output: 1
    arr = [5,4,-1,7,8]
    k = len(arr)
    print(subarray_sum(arr, k))  # Output: 23           


# build the binary search of divide and conquer 

def search(arr, target):

    high = len(arr) - 1
    low = 0

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# example usage

if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    target = 5
    result = search(arr, target)
    print(f"Element found at index: {result}" if result != -1 else "Element not found")
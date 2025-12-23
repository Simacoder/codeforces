# Square of a sorted array

def sorted_sqaured(nums):
    sqaured = []
    for num in nums:
        sqaured.append(num * num)
    sqaured.sort()
    return sqaured

if __name__ == "__main__":
    nums = [-4, -1, 0, 3, 10]
    print(sorted_sqaured(nums))  # Output: [0, 1, 9, 16, 100]
    print("another test case:")
    nums = [-7, -3, 2, 3, 11]
    print(sorted_sqaured(nums))  # Output: [4, 9, 9, 49, 121]

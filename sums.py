#  running sum

def running_sum(nums):
    result = [nums[0]]

    for i in range(1, len(nums)):
        result.append(result[i -1] + nums[i])
    
    return result


a = [1, 2, 3, 4, 5]

print(running_sum(a))

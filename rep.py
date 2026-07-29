def num_s(nums):
    x = set()
    for num in nums: 
        if num in x:
            return True
        x.add(num)
    return False
print(num_s([1,2,11,2,3]))
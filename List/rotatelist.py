#[1,5,3,6,9,8,5]
def rotate_right(nums, k):
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    # Using slicing (pythonic & O(n))
    return nums[-k:] + nums[:-k]


print(rotate_right([1,5,6,7,8,10,11,13,14],3))
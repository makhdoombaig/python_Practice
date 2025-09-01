#second min and second max from list
def secondmax_min(nums):
    min = max = nums[0]
    smin = smax = nums[0]

    for x in nums:
        if x > max:
            smax = max
            max = x

        if x < min :
            smin = min
            min = x

    return smin, smax

def max_min(nums):
    min = max = nums[0]

    for x in nums:
        if x > max:
            max = x

        if x < min :
            min = x

    return max, min

def max_min1(nums):
    return max(nums),min(nums)

def secondmax_min1(nums):
  nums.remove(min(nums))
  smin = min(nums)

  nums.remove(max(nums))
  smax = max(nums)

  return smin, smax

print (max_min([2,5,6,9,10,1,0,69,2,3]))
print (secondmax_min([2,5,6,9,10,1,0,69,2,3]))

print (max_min1([2,5,6,9,10,1,0,69,2,3]))
print (secondmax_min1([2,5,6,9,10,1,0,69,2,3]))
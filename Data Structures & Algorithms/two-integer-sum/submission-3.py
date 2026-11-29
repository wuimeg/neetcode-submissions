# sorting solution, using two pointers
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # sort array in ascending
        # nums_sorted = sorted((num, i) for i, num in enumerate(nums))
        idx = sorted(range(len(nums)), key=lambda k: nums[k])
        
        # initialise two pointers: i at the start of the array, and j at the end of the array
        i = 0
        j = len(idx) - 1

        # compute sum of nums[i] and nums[j]:
        # if sum < target, then we increase sum by incrementing i
        # if sum > target, decrease sum by decrementing j
        while i < j:
            cur = nums[idx[i]] + nums[idx[j]]
            if cur == target:
                return sorted([idx[i], idx[j]])
            elif cur < target:
                i += 1
            else:
                j -= 1
        return []


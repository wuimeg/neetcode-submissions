# hashmap solution
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            # create hashmap of all indices and values in nums
            positions = {}  # key = value, value = index

            # iterate through array, checking if the current element's complement (target - nums[i] = nums[j]) 
            # exists in the hash map.
            for i in range(len(nums)):
                complement = target - nums[i] 
                if complement in positions:
                    return [positions[complement], i]
                positions[nums[i]] = i
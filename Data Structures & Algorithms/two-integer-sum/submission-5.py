# hashmap solution
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create hashmap of all indices and values in nums
        seen_positions = {}  # value -> index, for numbers already seen

        # iterate through array, checking if the current element's complement (target - nums[i] = nums[j]) 
        # exists in the hash map.
        for i in range(len(nums)):
            complement = target - nums[i] 

            if complement in seen_positions:
                return [seen_positions[complement], i]
                
            seen_positions[nums[i]] = i

        return[]
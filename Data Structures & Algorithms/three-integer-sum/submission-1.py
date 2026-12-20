# Binary search solution O(n^2logn)
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Binary search helper function
        def binarySearch(target, l, r):
            # Define middle
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] == target:
                    return True
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return False

        # Input must be sorted for binary search
        nums.sort()
        n = len(nums)

        result = []
        for i in range(n):
            if nums[i] > 0:  # Input is sorted, so positive i values automatically eliminated
                break
            if i > 0 and nums[i] == nums[i-1]:  # SKIP DUPLICATES
                continue

            for j in range(i + 1, n):
                if j > i + 1 and nums[j] == nums[j-1]: # SKIP DUPLICATES
                    continue
                # Binary search for target, in rest of array:
                # nums[i] = -(nums[j] + nums[k]) 
                # nums[k] = -(nums[i] + nums[j])

                # Define variables for binary search
                target = -(nums[i] + nums[j])
                l, r = j + 1, n - 1

                if binarySearch(target, l, r):
                    result.append([nums[i], nums[j], target])
        
        return result

''' 
Example input: [-1, 0, 1, 2, -1, -4] 
which is [-4, -1, -1, 0, 1, 2] sorted
i=-4: try each number after for j, and for each try, we binary search for k.
i=-1: try j=-1, 
 





'''
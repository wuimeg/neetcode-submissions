# Two pointer solution — O(logn)
# O(n) time, O(1) space
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:        
        # Two pointers (l and r) can start at numbers[0] and numbers[len(numbers) - 1].
        # If all input was guaranteed to be positive, we could skip searching numbers higher than the target. 
        l, r = 0, len(numbers) - 1
        while l < r:  
            sum = numbers[l] + numbers[r]
            if sum == target: return [l + 1, r + 1]  # 1-indexed, so add 1 in answer

            # If sum < target, then increment l.
            if sum < target:
                    l += 1

            # If sum > target, then decrement r.
            if sum > target:
                r -= 1

        return []
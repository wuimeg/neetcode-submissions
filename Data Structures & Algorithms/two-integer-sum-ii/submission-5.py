# Constraints: No need to handle 0 input, max input is 30,000, so want solution of O(nlogn) or faster.
# Naive solution: brute force, nested for loop, checking every possible pair O(n^2)

# Sorted input implies a divide-and-conquer solution, ie. binary search
# instead of brute force to find the complement — O(nlogn) time, O(1) space
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # for each number, find the complement, and binary search to find it (target - numbers[i])
        n = len(numbers)

        for i in range(n):
            complement = target - numbers[i]
            l, r = i + 1, n - 1  # only search RHS of i (we already checked LHS)

            while l <= r: 
                # define MID of search array
                mid = (l + r) // 2

                # we always see if mid = complement
                if numbers[mid] == complement: 
                    return [i+1, mid+1] # 1-indexed
                # if target complement is higher, search RHS of MID (change l pointer)
                elif complement > numbers[mid]: 
                    l = mid + 1
                # if target complement is lower, search LHS of MID (change r pointer)
                else: 
                    r = mid - 1

                # once l meets r, we know the complement isn't in the array  -->  i isn't part of sum

        return []
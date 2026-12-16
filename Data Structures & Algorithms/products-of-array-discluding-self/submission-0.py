# prefix & suffix solution 
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # initialise arrays
        pref_products = [1] * n
        suff_products = [1] * n
        # calculate product (O(1) time) of all elements except for i
        # construct prefix and suffix product arrays --> O(n) time & space
        for i in range(1, n):   # start: 1 (skip first, already =1)
            pref_products[i] = pref_products[i-1] * nums[i-1] # element at i-1, multiplied by previous pref_products

        for i in range(n-2, -1, -1):   # start: -2 (skip last, already =1), stop: -1 (to include i=0), go backwards
            suff_products[i] = suff_products[i+1] * nums[i+1] # element at i+1, multiplied by previous suff_products

        result = []
        for i in range(len(nums)):
            result.append(pref_products[i] * suff_products[i])

        return result
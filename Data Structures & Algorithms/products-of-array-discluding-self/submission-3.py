# prefix & suffix solution (optimal)
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # start results array as prefix_products array
        results = [1] * n
        for i in range(1, n):
            results[i] = nums[i-1] * results[i-1]

        suffix_product = 1
        # shrink suffix_products array into a running suffix_product variable
        for i in range(n-1, -1, -1):
            results[i] *= suffix_product
            suffix_product *= nums[i]
        
        return results
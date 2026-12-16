# hash set
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0

        # Check if number is beginning of a sequence (don't track sub-sequences of longer sequences)
        # by checking for consecutive lower number.
        for num in nums_set:
            if (num - 1) not in nums_set:
                seq_length = 1  # start counting from the number
                # if consecutive higher number exists, add to count
                while (num + 1) in nums_set:
                    seq_length += 1
                    num += 1
                    
                longest = max(longest, seq_length)

        return longest


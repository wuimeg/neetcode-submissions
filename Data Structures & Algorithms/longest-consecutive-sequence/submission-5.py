# Hash set
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            # First, check if number is beginning of a sequence (don't track sub-sequences)
            # by checking if consecutive lower number exists --> start counting from that number.
            if (num - 1) not in nums_set:
                seq_length = 1 
                # If consecutive higher number exists, increment the length of the number.
                while (num + 1) in nums_set:
                    seq_length += 1
                    num += 1
                
                # Check if this sequenct is longest.
                longest = max(longest, seq_length)

        return longest


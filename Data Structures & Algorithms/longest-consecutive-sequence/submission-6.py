# Hash map: Store sequence length at each boundary (fragmentation idea)
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lengths = {}  # all nums' lengths are initially 0
        longest = 0

        for num in nums:
            # Check if number is already included in/at the boundary of an island (if length already marked).
            # If yes, then ignore. 
            if num in lengths:
                continue

            # If no, check if neighbours are islands --> join onto them OR or bridge them.
            left_island_length = lengths.get(num - 1, 0)
            right_island_length = lengths.get(num + 1, 0)
            merged_length = left_island_length + 1 + right_island_length

            # Do so by updating length of island, alongside left/right neighbours.
            lengths[num] = merged_length
            lengths[num - left_island_length] = merged_length  # left_island_length = 0, if no left neighbour
            lengths [num + right_island_length] = merged_length

            # Check if new longest found.
            longest = max(longest, merged_length)
        
        return longest


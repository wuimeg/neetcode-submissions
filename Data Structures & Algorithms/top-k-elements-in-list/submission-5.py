# bucket sort
# freqs: maps number → count
# buckets: maps count → numbers
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build frequency map 
        # O(n) time
        # O(n) space
        freqs = defaultdict(int)
        for num in nums:
            freqs[num] += 1
        
        # create n buckets (stored as list of buckets, aka. list of lists)
        # frequencies range from 1 to n
        # O(n) time — added, not multiplied
        buckets = [[] for i in range(len(nums))]

        # assign each number into frequency bucket, from dict
        for num, count in freqs.items():
            buckets[count - 1].append(num)  # 0-indexed (idx=0 <--> frequency=1)

        result_list = []
        # scan buckets from high to low, to stop early (as soon as we have most frequent k numbers)
        for bucket in range(len(buckets) - 1, -1, -1):   # stop at idx=-1, because we made bucket o-indexed
            for num in buckets[bucket]:
                result_list.append(num)
                if len(result_list) == k:
                    return result_list

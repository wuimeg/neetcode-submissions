# naïve solution
# build frequency table, sort by values (desc), then return dict items corresponding to first k list items
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build hash map storing frequency of each number {number: frequency}
        freqs = defaultdict(int)
        for num in nums:
            freqs[num] += 1

        # create list of nums, sorted by frequency (ascending)
        sorted_nums = sorted(freqs, key=lambda x: freqs[x])

        # return list of dict keys, for most frequent k values (last k items in list)
        return sorted_nums[-k:]   # list[start:stop:step]
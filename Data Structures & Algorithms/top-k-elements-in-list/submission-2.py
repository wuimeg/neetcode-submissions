# build min-heap of k most frequent elements
# O(n) dict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build frequency map dictionary
        freqs = defaultdict(int)

        for num in nums:
            freqs[num] += 1

        min_heap = []
        # building the heap: looping through dict
        for num, count in freqs.items():
            # 1. heappush [frequency, value] pair from dict onto heap
            heapq.heappush(min_heap, (count, num))

            # 2. if heap size > k, remove smallest element from heap (first index of min heap)
            if len(min_heap) > k: heapq.heappop(min_heap)

        return [num for count, num in min_heap]
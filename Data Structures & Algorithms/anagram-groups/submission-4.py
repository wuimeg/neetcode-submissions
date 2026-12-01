# dict of character frequency arrays
# time complexity is O(m•n)
# space complexity is O(m•n)
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dict: frequency tables as keys, strings with that frequency table as values
        ana_groups = defaultdict(list)

        # repeat m times. O(m•n)
        for word in strs:
            # build frequency array for each string. O(n)
            count = [0] * 26
            for char in word:
                count[ord(char.lower()) - ord('a')] += 1
            
            # add to dict: frequency array as key, word as value. 
            # tuple(count) + hashing is O(1). append is O(1).
            ana_groups[tuple(count)].append(word)  # adds word to list value of that dict entry. 

        return list(ana_groups.values())
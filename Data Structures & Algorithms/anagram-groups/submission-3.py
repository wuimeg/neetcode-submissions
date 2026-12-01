# dict of character frequency arrays
# space complexity is O(m•n)
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dict: frequency tables as keys, strings with that frequency table as values
        ana_groups = defaultdict(list)

        for word in strs:
            # make a frequency array for each string. O(n)
            count = [0] * 26
            for char in word:
                count[ord(char.lower()) - ord('a')] += 1
            
            # add to dict: frequency array as key, word as value. O(m)
            ana_groups[tuple(count)].append(word)  # adds word to list value of that dict entry

        return list(ana_groups.values())
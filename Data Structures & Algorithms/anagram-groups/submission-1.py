class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_groups = {}
        # example dict: {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"]}
        # space complexity = O(m•n)

        for i in range(len(strs)):
            # if sorted(word) is already in dict, add to same anagram group
            # note. convert sorted(word) back into a string, using "".join
            word_sorted = "".join(sorted(strs[i]))  # "".join() = O(n), where n = length of longest string, since we build string of n chars
            # sorted() = O(k•logk), since we sort n chars at most

            if word_sorted in ana_groups:  #.append() = O(n) on avg, since hashing a string of length k takes O(k); dictionary lookup O(1) on avg
                ana_groups[word_sorted].append(strs[i])

            else:  # no existing group, so start new anagram group
                ana_groups[word_sorted] = [strs[i]]

        # only return values in dict, as list of (anagram group) lists  
        return list(ana_groups.values())
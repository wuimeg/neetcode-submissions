class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_groups = {}
        # example dict: {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"]}
        for i in range(len(strs)):
            # if sorted(word) is already in dict, add to same anagram group
            # note. convert sorted(word) back into a string, using "".join
            word_sorted = "".join(sorted(strs[i]))

            if word_sorted in ana_groups:
                ana_groups[word_sorted].append(strs[i])

            else:  # no existing group, so start new anagram group
                ana_groups[word_sorted] = [strs[i]]

        # only return values in dict, as list of (anagram group) lists  
        return list(ana_groups.values())
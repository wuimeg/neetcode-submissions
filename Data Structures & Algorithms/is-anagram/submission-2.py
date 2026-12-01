# direct-address table
# use array, fixed size of 26, and map each character's frequency directly in alphabetical slot
# cons: doesn't work for mixed case
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        # create frequency array, initialised to 0 counts of 26 letters
        count = [0] * 26

        for i in range(len(s)):
            # increment count of char at s[i].         note. to get 0-based index, minus ord('a')
            count[ord(s[i]) - ord('a')] +=1

            # decrement count of char at t[i]
            count[ord(t[i]) - ord('a')] -=1

        # scan through frequency array -> if any value is not 0, then strings are NOT anagrams
        return all(char == 0 for char in count)
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # initialise two pointers
        l, r = 0, len(s) - 1

        while l < r:
            # skip any non-alphanumeric characters
            while (l < r) and not s[l].isalnum():
                l += 1
            while (r > l) and not s[r].isalnum():
                r -= 1
            # check equivalence
            if s[l].lower() != s[r].lower():
                return False
            # update pointers
            l += 1
            r -= 1
        return True
        
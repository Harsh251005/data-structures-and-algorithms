"""
Problem: Valid Anagram
Link:    https://leetcode.com/problems/valid-anagram/
Topic:   arrays_hashing
Level:   Easy
Date:    2026-12-11
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        s_ext = {}

        for letter in s:
            if letter in s_ext:
                s_ext[letter] += 1
            else:
                s_ext[letter] = 1

        for letter in t:
            if letter in s_ext and s_ext[letter] > 0:
                s_ext[letter] -= 1
            else:
                return False
        return True




if __name__ == "__main__":
    sol = Solution()
    print(sol.isAnagram("anagram", "nagaram"))  # expected True
    print(sol.isAnagram("rat", "car"))  # expected False
    print(sol.isAnagram("a", "ab"))  # expected False
    print(sol.isAnagram("ab", "a"))  # expected False
    print(sol.isAnagram("aab", "abb"))  # expected False



"""
NOTES
Pattern:  Hash map counting. Return False early if lengths differ. Count each
          letter of s in a dict (letter -> count), then walk t and subtract 1
          per letter. If a letter is missing or its count is already 0, return
          False. Equal lengths + no count going below 0 means every count ends
          at 0, so it's an anagram.
Mistake:  
Time:     O(2n)
Space:    O(1)
Time Taken: Optimal: 19 mins
"""

"""
Problem: Contains Duplicate
Link:    https://leetcode.com/problems/contains-duplicate/
Topic:   arrays_hashing
Level:   Easy
Date:    2026-12-11
"""
from typing import List


class Solution:
    def containsDuplicateBrute(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[j] == nums[i]:
                    return True
        return False

    def containsDuplicateOptimal(self, nums: List[int]) -> bool:
        ext = set()

        for num in nums:
            if num in ext:
                return True
            ext.add(num)

        return False




if __name__ == "__main__":
    s = Solution()
    print("BRUTE FORCE APPROACH")
    print(s.containsDuplicateBrute([1, 2, 3, 1]))  # expected True
    print(s.containsDuplicateBrute([1, 2, 3, 4]))  # expected False
    print(s.containsDuplicateBrute([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # expected True

    print("\nOPTIMAL APPROACH")
    print(s.containsDuplicateOptimal([1, 2, 3, 1]))  # expected True
    print(s.containsDuplicateOptimal([1, 2, 3, 4]))  # expected False
    print(s.containsDuplicateOptimal([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # expected True


"""
NOTES
Pattern:  Brute force: nested loop; Optimal: Use set as an extra space
Mistake:  Tried to avoid the extra space and was trying to get to optimal solution by just using a single loop.
Time:     Brute Force: O(n²); Optimal: O(n)
Space:    Brute Force: O(1); Optimal: O(n)
Time Taken: Brute Force: 1:30 min; Optimal: 10:30 min
"""

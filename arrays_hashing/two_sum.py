"""
Problem: Two Sum
Link:    https://leetcode.com/problems/two-sum/
Topic:   arrays_hashing
Level:   Easy
Date:    2026-12-11
"""
from typing import List


class Solution:
    def twoSumBrute(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

        return []

    def twoSumOptimal(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            if target - nums[i] in seen:
                return [seen[target - nums[i]], i]
            seen[nums[i]] = i
        return []


if __name__ == "__main__":
    sol = Solution()
    print("BRUTE FORCE APPROACH")
    print(sol.twoSumBrute([2, 7, 11, 15], 9))  # expected [0, 1]
    print(sol.twoSumBrute([3, 2, 4], 6))  # expected [1, 2]
    print(sol.twoSumBrute([3, 3], 6))  # expected [0, 1]
    print(sol.twoSumBrute([0, 2, 1, 3], 4))  # expected [2, 3]

    print("\nOPTIMAL APPROACH")
    print(sol.twoSumOptimal([2, 7, 11, 15], 9))  # expected [0, 1]
    print(sol.twoSumOptimal([3, 2, 4], 6))  # expected [1, 2]
    print(sol.twoSumOptimal([3, 3], 6))  # expected [0, 1]
    print(sol.twoSumOptimal([0, 2, 1, 3], 4))  # expected [2, 3]


"""
NOTES
Pattern:  Brute force: check every pair with two nested loops.
          Optimal: hash map (number -> index). For each number, check if
          target - number is already in the map; if yes, that's the pair.
          Otherwise store the current number and move on.
Mistake:  Brute force inner loop started at 1 instead of i + 1, so it could
          pair an element with itself ([0, 2, 1, 3], 4 gave [1, 1]).
Time:     Brute Force: O(n²); Optimal: O(n)
Space:    Brute Force: O(1); Optimal: O(n)
Time Taken: Brute Force: 2:45 min; Optimal: 7:00 min
"""

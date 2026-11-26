class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for j, num in enumerate(nums):
            if (target - num) in seen:
                return [seen[target-num], j]
            else:
                seen[num] = j
        return seen
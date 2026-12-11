class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 4 5 6
        # {4, 6}

        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            seen[n] = i

            
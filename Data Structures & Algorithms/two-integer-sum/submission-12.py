class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 3 4 5 6
        #       On2, O1

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
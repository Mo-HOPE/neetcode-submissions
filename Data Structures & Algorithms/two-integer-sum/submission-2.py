class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        twoSumMap = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in twoSumMap:
                return [twoSumMap[complement], i]

            twoSumMap[nums[i]] = i
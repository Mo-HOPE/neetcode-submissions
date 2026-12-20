class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        twoSumMap = {}

        for i in range(len(nums)):
            if nums[i] not in twoSumMap:
                twoSumMap[nums[i]] = i
            elif target == 2*nums[i]:
                return [twoSumMap[target - nums[i]], i]


            if target - nums[i] in twoSumMap and i != twoSumMap[target - nums[i]]:
                return [ twoSumMap[target - nums[i]] , i ]
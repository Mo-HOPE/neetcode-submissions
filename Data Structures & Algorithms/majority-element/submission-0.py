class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        majLengh = len(nums)/2

        countMap = dict()

        for i in nums:
            countMap[i] = countMap.get(i, 0) + 1
            if countMap[i] >= majLengh:
                return i
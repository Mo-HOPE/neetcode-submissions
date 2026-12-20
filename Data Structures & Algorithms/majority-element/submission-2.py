class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        candidate, count = 0, 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate







# class Solution:
#     def majorityElement(self, nums: List[int]) -> int:
        
#         majLengh = len(nums)/2

#         countMap = dict()

#         for i in nums:
#             countMap[i] = countMap.get(i, 0) + 1
#             if countMap[i] >= majLengh:
#                 return i
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        numsHistory = set()
        for num in nums:
            numsHistory.add(num)

        if len(numsHistory) != len(nums):
            return True
        else:
            return False
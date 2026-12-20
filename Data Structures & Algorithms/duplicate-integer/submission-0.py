class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        numsHistory = {}
        for num in nums:
            numsHistory[num] = numsHistory.get(num, 0) + 1
        
        for value in numsHistory.values():
            if value >= 2:
                return True
        
        return False
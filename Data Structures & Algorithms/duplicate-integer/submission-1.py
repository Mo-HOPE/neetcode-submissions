class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        numsHistory = {}
        for num in nums:
            numsHistory[num] = numsHistory.get(num, 0) + 1
            if numsHistory[num] >= 2:
                return True

        return False
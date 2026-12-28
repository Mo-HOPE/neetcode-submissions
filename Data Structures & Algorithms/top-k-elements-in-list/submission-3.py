class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # bucket sort
        count = dict()
        freq = [[] for i in range(len(nums)+1)] 
        res = [] 
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        for key,value in count.items():
            freq[value].append(key)
        
        for i in range(len(freq)-1, 0 , -1):
            for j in freq[i]:
                res.append(j)
            if len(res) >= k:
                break
        return res
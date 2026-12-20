class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        chrsHistory1 = {}
        chrsHistory2 = {}

        if len(s) != len(t):
            return False
        
        for i in range(len(s)):

            chrsHistory1[s[i]] = chrsHistory1.get(s[i], 0) + 1
            chrsHistory2[t[i]] = chrsHistory2.get(t[i], 0) + 1
        
        for key, value in chrsHistory1.items():
            if key in chrsHistory2:
                if chrsHistory2[key] != value:
                    return False
            else:
                return False
        
        return True
            

            

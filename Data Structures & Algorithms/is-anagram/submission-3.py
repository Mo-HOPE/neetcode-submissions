class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        chrsHistory = {}

        for i in range(len(s)):
            chrsHistory[s[i]] = chrsHistory.get(s[i], 0) + 1
            chrsHistory[t[i]] = chrsHistory.get(t[i], 0) - 1

        for value in chrsHistory.values():
            if value != 0:
                return False

        return True
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        longestPrefix = []
        for i in strs[0]:
            longestPrefix.append(i)

        for word in strs[1:]:
            for i in range(len(longestPrefix)):
                if i < len(word) and i < len(longestPrefix):
                    if word[i] != longestPrefix[i]:
                        longestPrefix = longestPrefix[0:i]
                else:
                    longestPrefix = longestPrefix[0:i]

        return "".join(longestPrefix)
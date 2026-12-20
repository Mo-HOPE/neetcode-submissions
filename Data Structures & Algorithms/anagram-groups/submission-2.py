class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        wordsMap = dict()
        for word in strs:
            charsfrequency = [0] * 26 
            for char in word:
                charsfrequency[ord(char) - ord('a')] += 1
            wordKey = tuple(charsfrequency)

            if wordKey not in wordsMap:
                wordsMap[wordKey] = []
            wordsMap[wordKey].append(word)
        
        return list(wordsMap.values())

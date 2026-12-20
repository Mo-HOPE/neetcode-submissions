class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        prefixLength = len(strs[0])

        for j in range(1, len(strs)):
            i = 0

            while i < prefixLength and i < len(strs[j]):
                if strs[0][i] != strs[j][i]:
                    break

                i += 1

            prefixLength = i

            if prefixLength == 0:
                return ""

        return strs[0][:prefixLength]
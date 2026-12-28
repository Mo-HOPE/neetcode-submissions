class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded_string = []
        for word in strs:
            encoded_string.append(f"{len(word)}#{word}")
        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:

        decoded_list = []
        length = ""
        counter = 0
        while counter < len(s):
            word = ""
            if s[counter].isdigit():
                length += s[counter]
                counter += 1
            elif s[counter] == '#':
                end = int(length)
                word = s[counter + 1: counter + 1 + end]
                decoded_list.append(word)
                length = ""
                counter = counter + end + 1
        return decoded_list

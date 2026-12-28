class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = []

        for word in strs:
            encoded_string.append(f"{len(word)}#{word}")

        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        decoded_list = []
        counter = 0

        while counter < len(s):
            length = 0

            while s[counter] != '#':
                length = length * 10 + int(s[counter])
                counter += 1

            counter += 1
            decoded_list.append(s[counter:counter + length])
            counter += length

        return decoded_list
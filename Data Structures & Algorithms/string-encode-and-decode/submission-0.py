class Solution:

    def encode(self, strs: List[str]) -> str:
        
        result = ""
        for word in strs:
            appended_word = str(len(word)) + "#" + word
            result += appended_word

        return result



    def decode(self, s: str) -> List[str]:

        i = 0
        word_list = []
        num = ""
   
        while (i<len(s)):
            if s[i] != "#":
                num += s[i]
                i += 1
            elif s[i] == "#":
                word = s[i+1:int(num)+i+1]
                word_list.append(word)
                i += int(num) + 1
                num = ""

        return word_list


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1 = len(word1)
        n2 = len(word2)
        result = ""

        i = 0 
        j = 0

        while i < n1 and j < n2: 
            if ord(word1[i]) < ord(word2[j]): 
                result += word1[i]
                result += word2[j]
            else: 
                result += word1[j]
                result += word2[i]
            i += 1
            j += 1

        while i < n1: 
            result += word1[i]
            i += 1

        while j < n2: 
            result += word2[j]
            j += 1

        return result
    

        
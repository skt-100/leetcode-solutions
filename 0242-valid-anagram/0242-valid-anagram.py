class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n1 = len(s)
        n2 = len(t)
        freq_1 = {}
        freq_2 = {}

        for i in range(n1): 
            if s[i] in freq_1: 
                freq_1[s[i]] = freq_1[s[i]] + 1
            else: 
                freq_1[s[i]] = 1

        
        for i in range(n2): 
            if t[i] in freq_2: 
                freq_2[t[i]] = freq_2[t[i]] + 1
            else: 
                freq_2[t[i]] = 1
        
        return freq_1 == freq_2
        
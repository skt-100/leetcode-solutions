class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        n = len(strs)
        ref = strs[0]
        result = ""

        for i in range(len(ref)): 
            for j in range(1,n):
                if i == len(strs[j]) or ref[i] != strs[j][i]:
                    return result
            
            result += strs[0][i]
        
        return result
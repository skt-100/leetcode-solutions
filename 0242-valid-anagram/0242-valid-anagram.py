class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n1 = len(s)
        n2 = len(t)
        count_s = {}
        count_t = {}

        if n1 != n2: 
            return False

        for i in range(n1):
            if s[i] in count_s: 
                count_s[s[i]] = count_s[s[i]] + 1
            else: 
                count_s[s[i]] = 1

            if t[i] in count_t: 
                count_t[t[i]] = count_t[t[i]] + 1
            else: 
                count_t[t[i]] = 1

        return count_s == count_t
        
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}

        for s in strs: 
            sorted_s = "".join(sorted(s))

            if sorted_s not in freq:
                freq[sorted_s] = []
            
            freq[sorted_s].append(s)

        return list(freq.values())
        
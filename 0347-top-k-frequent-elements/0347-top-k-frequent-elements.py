class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashing_map = {}
        for num in nums: 
            if num in hashing_map: 
                hashing_map[num] += 1
            else: 
                hashing_map[num] = 1

        top_k = []
        for _ in range(k): 
            best_key = None
            best_freq = -1

            for key, value in hashing_map.items(): 
                if (key not in top_k) and (value > best_freq): 
                    best_key = key
                    best_freq = value

            if best_key is not None: 
                top_k.append(best_key)
            
        return top_k
        
        

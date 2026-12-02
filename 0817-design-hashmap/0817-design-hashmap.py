class MyHashMap:

    def __init__(self):
        self.size = 1000
        self.data = [[] for _ in range(self.size)]
        
    def put(self, key: int, value: int) -> None:
        bucket = key % self.size
        for lst in self.data[bucket]: 
            if key == lst[0]: 
                lst[1] = value
                return 
        self.data[bucket].append([key,value])   

    def get(self, key: int) -> int:
        bucket = key % self.size
        for lst in self.data[bucket]: 
            if key == lst[0]: 
                return lst[1]
        
        return -1
    
    def remove(self, key: int) -> None:
        bucket = key % self.size
        for i, lst in enumerate(self.data[bucket]): 
            if key == lst[0]: 
                self.data[bucket].pop(i)
                return

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
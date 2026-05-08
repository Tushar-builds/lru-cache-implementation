"""cache storage interface"""
class CacheStorage:
    def get(key):
        pass

    def put(key,value):
        pass

    def remove(key):
        pass

    def isFull():
        pass



class InMemoryCacheStorage(CacheStorage):
    def __init__(self,capacity):
        self.map = {}
        self.capacity = capacity

    def get(self,key):
        return self.map.get(key)
    
    def put(self,key,val):
        self.map[key] = val

    def remove(self,key):
        self.map.pop(key)
  
    def isFull(self):
        return len(self.map) >= self.capacity

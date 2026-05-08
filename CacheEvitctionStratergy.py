from collections import deque

"""Cache Eviction Stratergy Interface"""
class CacheEvictionStratergy:
    def evict_key():
        pass
    def keyAccesed(key):
        pass


class LRUEvictionStratergy(CacheEvictionStratergy):
    def __init__(self):
        self.accessOrderList = deque()
        self.existingKeys = set()
    
    def evict_key(self):
        key_to_be_removed = self.accessOrderList.popleft()
        self.existingKeys.remove(key_to_be_removed)
        return key_to_be_removed
    
    def keyAccesed(self,key):
        if(self.existingKeys.__contains__(key)):
            self.accessOrderList.remove(key)

        self.existingKeys.add(key)
        self.accessOrderList.append(key)





        



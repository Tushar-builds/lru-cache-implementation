from CacheStorage import InMemoryCacheStorage
from CacheEvitctionStratergy import LRUEvictionStratergy



class Cache:
    # something for storage should be extensible
    # something to handle evitiction but it should b extensible
    def __init__(self,cache_storage,cache_eviction_stratergy):
        self.storage = cache_storage
        self.evictionStratergy = cache_eviction_stratergy

    def get(self,key):
        value = self.storage.get(key)
        self.evictionStratergy.keyAccesed(key)
        return value
    def put(self,key,value):
        if(self.storage.isFull() and self.storage.get(key)==None):
            key_to_remove = self.evictionStratergy.evict_key()
            self.storage.remove(key_to_remove)

        self.storage.put(key,value)
        self.evictionStratergy.keyAccesed(key)

capacity = 3
cache_storage = InMemoryCacheStorage(capacity)
cache_eviction_stratergy = LRUEvictionStratergy()

cache = Cache(cache_storage,cache_eviction_stratergy)

cache.put("1","Apple")
cache.put("2","Banana")
cache.put("3","Orange")
cache.put("4","mango")
cache.put("5","dates")
cache.put("6","Grapes")

print(cache.get("6"))
print(cache.get("5"))
print(cache.get("4"))
cache.put("7","honey")
print(cache.get("6"))
print(cache.get("5"))
print(cache.get("4"))

        

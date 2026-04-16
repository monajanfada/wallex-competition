from data_structures.linked_list import LinkedList

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [LinkedList() for _ in range(size)]

    def _hash(self, key):
        hash_value = 2166136261
        for char in key:
            hash_value = (hash_value ^ ord(char)) * 16777619
        return hash_value % self.size

    def hset(self, hash_name, key, value):
        index = self._hash(hash_name)
        bucket = self.table[index]
        bucket.update(key, value)

    def hget(self, hash_name, key):
        index = self._hash(hash_name)
        bucket = self.table[index]
        return bucket.find(key)
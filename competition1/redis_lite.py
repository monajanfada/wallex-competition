from data_structures.patricia_trie import PatriciaTrie
from data_structures.hash_table import HashTable
from data_structures.avl_tree import AVLTree

class RedisLite:
    def __init__(self):
        self.key_value_store = PatriciaTrie()
        self.hash_table_store = {}
        self.sorted_set_store = {}

    # ----------------- Key-Value Store -----------------
    def set(self, key, value):
        self.key_value_store.insert(key, value)

    def get(self, key):
        return self.key_value_store.search(key)

    # ----------------- Hash Table Store -----------------
    def hset(self, hash_name, key, value):
        if hash_name not in self.hash_table_store:
            self.hash_table_store[hash_name] = HashTable()
        self.hash_table_store[hash_name].hset(hash_name, key, value)

    def hget(self, hash_name, key):
        if hash_name not in self.hash_table_store:
            return None
        return self.hash_table_store[hash_name].hget(hash_name, key)

    # ----------------- Sorted Set Store -----------------
    def zadd(self, set_name, score, key):
        if set_name not in self.sorted_set_store:
            self.sorted_set_store[set_name] = AVLTree()
        self.sorted_set_store[set_name].insert(key, score)

    def zrank(self, set_name, key):
        if set_name not in self.sorted_set_store:
            return None
        return self.sorted_set_store[set_name].rank(key)

    def zrange(self, set_name, start, end):
        if set_name not in self.sorted_set_store:
            return None
        return self.sorted_set_store[set_name].range(start, end)
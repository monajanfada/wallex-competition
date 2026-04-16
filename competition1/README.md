# RedisLite: A Simple Redis-like System

**RedisLite** is a simplified version of Redis, designed to replicate basic Redis functionality such as key-value stores, hash tables, and sorted sets. This project was implemented using modular data structures such as binary trees, linked lists, Patricia tries, and AVL trees. The purpose of this implementation is to offer a lightweight, educational example of how fundamental data structures can be used to replicate core Redis functionality.

## Features
- **Key-Value Store**: Supports storing and retrieving key-value pairs using a Patricia Trie.
- **Hash Tables**: Implements hash tables with collision resolution using linked lists.
- **Sorted Sets**: Implements sorted sets using an AVL tree, providing ranked access to sorted elements.
  
## Data Structures Used
- **Binary Tree**: A generic binary tree used as a foundation for other structures like AVL trees.
- **Linked List**: Handles collision resolution in the hash table.
- **Patricia Trie**: A compressed trie used for efficient key-value storage and retrieval.
- **AVL Tree**: A self-balancing binary tree used for the sorted set implementation.
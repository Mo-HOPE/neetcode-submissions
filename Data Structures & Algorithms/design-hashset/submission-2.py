# Separate chaining using linked lists with dynamic resizing
#
# k: number of buckets (capacity)
# m: number of stored unique keys
# n: number of possible integer keys in a contiguous range
#
# Add:      O(1) amortized average, O(k + m) worst case
# Remove:   O(1) average, O(min(m, ceil(n/k))) worst case
# Contains: O(1) average, O(min(m, ceil(n/k))) worst case
# Resize:   O(k + m)
# Space:    O(k + m)
#
# Assumes integer keys and good hash distribution for average cases.


class LinkedListNode:

    def __init__(self, key):
        self.key = key
        self.next = None


class MyHashSet:

    def __init__(self):
        self.capacity = 10007
        self.size = 0
        self.load_factor_threshold = 0.75
        self.buckets = [None] * self.capacity

    def add(self, key: int) -> None:
        bucket_index = self.get_bucket_index(key)
        curr = self.buckets[bucket_index]

        while curr:
            if curr.key == key:
                return
            curr = curr.next

        new_node = LinkedListNode(key)
        new_node.next = self.buckets[bucket_index]
        self.buckets[bucket_index] = new_node

        self.size += 1

        if self.size / self.capacity > self.load_factor_threshold:
            self.resize()

    def remove(self, key: int) -> None:
        bucket_index = self.get_bucket_index(key)
        curr = self.buckets[bucket_index]
        prev = None

        while curr:
            if curr.key == key:
                if prev is None:
                    self.buckets[bucket_index] = curr.next
                else:
                    prev.next = curr.next

                self.size -= 1
                return

            prev = curr
            curr = curr.next

    def contains(self, key: int) -> bool:
        bucket_index = self.get_bucket_index(key)
        curr = self.buckets[bucket_index]

        while curr:
            if curr.key == key:
                return True
            curr = curr.next

        return False

    def get_bucket_index(self, key):
        hash_value = 0

        if type(key) is int:
            return key % self.capacity

        elif type(key) is str:
            for char in key:
                # Polynomial rolling hashing
                hash_value = (hash_value * 31 + ord(char)) % self.capacity

        return hash_value

    def resize(self):
        old_buckets = self.buckets

        self.capacity *= 2
        self.buckets = [None] * self.capacity

        for head in old_buckets:
            curr = head

            while curr:
                next_node = curr.next

                bucket_index = self.get_bucket_index(curr.key)

                curr.next = self.buckets[bucket_index]
                self.buckets[bucket_index] = curr

                curr = next_node
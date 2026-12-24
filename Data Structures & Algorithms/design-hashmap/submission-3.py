class HashMapNode:

    def __init__(self, key: int, value: any) -> None:
        self.key = key
        self.value = value
        self.next = None


class MyHashMap:

    def __init__(self):
        
        self.capacity = 10007
        self.size = 0
        self.resize_factor = 0.75
        self.hash_map = [None] * self.capacity

    def put(self, key: int, value: int) -> None:
        pos = self.get_index(key)
        curr = self.hash_map[pos]
        while curr:
            if curr.key == key:
                curr.value = value
                return
            curr = curr.next
        new_node = HashMapNode(key, value)
        new_node.next = self.hash_map[pos]
        self.hash_map[pos] = new_node
        self.size += 1
        if self.size > self.capacity * self.resize_factor:
            self.resize()
        return

    def get(self, key: int) -> int:
        pos = self.get_index(key)
        curr = self.hash_map[pos]
        while curr:
            if curr.key == key:
                return curr.value
            curr = curr.next
        return -1

    def remove(self, key: int) -> None:
        pos = self.get_index(key)
        curr = self.hash_map[pos]
        prev = None

        while curr:
            if curr.key == key:
                if prev is None:
                    self.hash_map[pos] = curr.next
                else:
                    prev.next = curr.next

                self.size -= 1
                return

            prev = curr
            curr = curr.next
        
    def get_index(self, key: int) -> int:
        hash_result = 0

        if type(key) is int:
            return key%self.capacity
        elif type(key) is str:
            for i in key:
                hash_result = ((hash_result*31) + ord(key))%self.capacity
        
            return hash_result

    def resize(self) -> None:
        old_map = self.hash_map
        self.capacity *= 2
        self.hash_map = [None] * self.capacity
        
        for node in old_map:
                while node is not None:
                    next_node = node.next
                    pos = self.get_index(node.key)

                    node.next = self.hash_map[pos]
                    self.hash_map[pos] = node
                    node = next_node

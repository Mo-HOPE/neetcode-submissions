## separate chaining using linked lists o()

class LinkedListNode:

    def __init__(self, key):
        self.key = key
        self.next = None

class MyHashSet:

    def __init__(self):
        self.length = 10007
        self.setList = [None] * self.length


    def add(self, key: int) -> None:

        pos = key % self.length
        if self.setList[pos] == None:
            self.setList[pos] = LinkedListNode(key)
            return
        cur = self.setList[pos]
        if cur.key == key:
            return

        while cur.next:
            if cur.next.key == key:
                return
            cur = cur.next
        
        cur.next = LinkedListNode(key)

    def remove(self, key: int) -> None:

        pos = key % self.length
        if self.setList[pos] == None:
            return
        
        cur = self.setList[pos]
        if cur.key == key:
            self.setList[pos] = cur.next
            return

        while cur.next:
            if cur.next.key == key:
                cur.next = cur.next.next
                return

            cur = cur.next
        
        return        

    def contains(self, key: int) -> bool:
        pos = key % self.length
        if self.setList[pos] == None:
            return False
        
        cur = self.setList[pos]
        if cur.key == key:
            return True

        while cur.next:
            if cur.next.key == key:
                return True

            cur = cur.next
        
        return False 

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
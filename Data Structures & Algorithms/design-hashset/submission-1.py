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

        pos = self.getHash(key)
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

        pos = self.getHash(key)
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
        pos = self.getHash(key)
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
    
    def getHash(self, key):
        hashValue = 0

        if type(key) is int:
            return key%self.length
        
        elif type(key) is str:  
            for char in key:

                # polynomial rolling hashing
                hashValue = (hashValue * 31 + ord(char)) % self.length
        
        return hashValue

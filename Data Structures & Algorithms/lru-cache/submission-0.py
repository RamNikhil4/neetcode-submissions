class Node:
    def __init__(self,key: int,value:int):
        self.key=key
        self.val=value
        self.prev=None
        self.next=None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.hashMap={}
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next=self.tail
        self.tail.prev=self.head     

    def get(self, key: int) -> int:
        if key not in self.hashMap:
            return -1
        node=self.hashMap[key]
        node.prev.next=node.next
        node.next.prev=node.prev
        self.tail.prev.next=node
        node.prev=self.tail.prev
        node.next=self.tail
        self.tail.prev=node
        return node.val

    def put(self, key: int, value: int) -> None:
        if key  in self.hashMap:
            node=self.hashMap[key]
            node.val=value
            node.prev.next=node.next
            node.next.prev=node.prev
            last=self.tail
            last.prev.next=node
            node.prev=last.prev
            node.next=last
            last.prev=node
        else:
            node=Node(key,value)
            if len(self.hashMap)==self.capacity:
                first=self.head.next
                self.hashMap.pop(first.key)
                self.head.next=first.next
                first.next.prev=self.head
            self.hashMap[key]=node
            last=self.tail
            last.prev.next=node
            node.prev=last.prev
            node.next=last
            last.prev=node










        

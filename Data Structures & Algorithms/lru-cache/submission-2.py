class LRUCache:
    

    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.pairs = dict()
        self.least = None
        self.recent = None
        self.current = 0



    def get(self, key: int) -> int:
        if self.current == 0:
            return -1 
        if key in self.pairs:
            node = self.pairs[key]
            
            if self.current == 1:
                return node.value
            
            
        
            if self.recent != node:
                if node == self.least:
                    self.move_last_to_front()
                else:
                    self.move_to_front(node)
            return self.pairs[key].value        
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.pairs:
            ##self.pairs[key].value = value
            node = self.pairs[key]
            node.value = value
            if node != self.recent:
                if node == self.least:
                    self.move_last_to_front()
                else:
                    self.move_to_front(node)

        
        else:
            node = self.Node(key, value)
            self.pairs[key] = node
            if self.least == None or self.recent == None:
                self.least, self.recent = node, node 
                self.current += 1
            else:    
                self.recent.prev = node 
                node.next = self.recent
                self.recent = node 
                self.current += 1 
                if self.capacity < self.current:
                    least_key = self.least.key
                    self.pairs.pop(least_key)
                    self.least = self.least.prev
                    self.least.next = None
                
                

         
                
    


                    
        ##printmeep

    def move_last_to_front(self):
        node = self.least
        self.least = self.least.prev 
        self.least.next = None
        node.next = self.recent
        self.recent.prev = node 
        node.prev = None
        self.recent = node 

    def move_to_front(self, node):
        node.prev.next = node.next 
        node.next.prev = node.prev 
        node.next = self.recent
        self.recent.prev = node
        node.prev = None
        self.recent = node 
    
    
    class Node:

           
        def __init__(self, key, value):
            self.next = None
            self.prev = None
            self.key = key 
            self.value = value

        
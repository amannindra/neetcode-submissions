
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hashmap = {None: None}
        root = head
        while root != None:
            hashmap[root] = Node(root.val)
            root = root.next

        root = head
        # start = hashmap[root]
        # s = start
        while root:
            start = hashmap[root]
            start.next = hashmap[root.next]
            start.random = hashmap[root.random]
            root = root.next
        return hashmap[head]
        




        # start = Node(head.val, None, None)
        # root = head.next
        # hold_start = start
        
        # hashs = {head.val: None}
        # while root != None: 
        #     print(f'cont: {root.val}')  
        #     start.next = Node(root.val, None, None)
        #     start = start.next
        #     hashs[root.val] = root.random.val
        #     root = root.next
        # vals = ""
        # randoms = ""
        # print(f'hashs: {hashs}')
        
        # while hold_start != None:
        #     vals += f"{hold_start.val} -> "
        #     randoms += f"{hold_start.random} -> "
        #     hold_start = hold_start.next
        # print(f"vals: {vals}")
        # print(f"randoms: {randoms}")
        


        
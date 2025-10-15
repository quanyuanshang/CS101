# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy_head=ListNode(next=head)  # Create a dummy head to simplify edge cases
        current=dummy_head
        while current.next!=None:
            if current.next.val==val:
                current.next=current.next.next
            else:
                current=current.next
        
        return dummy_head.next
    


class MyLinkedList:

    def __init__(self):#如果创建 ListNode 时没有显式指定 val 的值，那么 val 默认取 0。
        self.dummy_head=ListNode()
        self.size=0

        

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        
        current = self.dummy_head.next
        for i in range(index):
            current = current.next

        

    def addAtHead(self, val: int) -> None:
        head=self.dummy_head.next
        add=ListNode(val,next=head)
        self.dummy_head.next=add
        self.size+=1


    def addAtTail(self, val: int) -> None:
        current=self.dummy_head
        for i in range(self.size):
            current=current.next
        add=ListNode(val,next=None)
        current.next=add
        self.size+=1



        

    def addAtIndex(self, index: int, val: int) -> None:
        if index<0 or index>self.size:
            return 
        
        current=self.dummy_head
        for i in range(index):
            current=current.next

        current.next=ListNode(val,current.next)
        self.size+=1


        

        

    def deleteAtIndex(self, index: int) -> None:
        if index<0 or index>=self.size:
            return -1    
        current=self.dummy_head
        for i in range(index):
            current=current.next
        current.next=current.next.next
        self.size-=1



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy_head=None
        cur=head
        pre=dummy_head


        while cur!=None:
            tmp=cur.next
            cur.next=pre
            pre=cur
            cur=tmp
        return pre
    



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy_head=ListNode(next=head)
        fast,slow=dummy_head,dummy_head
        for i in range(n+1):
            fast=fast.next
        while fast!=None:
            fast=fast.next
            slow=slow.next
        slow.next=slow.next.next
        return dummy_head.next


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        fast,slow=head,head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
            if fast==slow:
                index1=fast
                index2=head
                while index1!=index2:
                    index1=index1.next
                    index2=index2.next
                return index1
        return None
        




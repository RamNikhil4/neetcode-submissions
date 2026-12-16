# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow=head
        fast=head
        while fast and fast.next:
            slow = slow.next
            fast= fast.next.next
        prev=None
        curr=slow.next
        slow.next=None
        while curr is not None:
            temp=curr.next
            curr.next=prev
            prev=curr
            curr=temp 
        p=head
        q=prev
        while q is not None:
            temp1=p.next
            temp2=q.next
            p.next=q
            q.next=temp1
            p,q=temp1,temp2
        

       
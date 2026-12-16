# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow=head
        fast=head
        ans=head
        p=head.next
        while fast and fast.next:
            slow = slow.next
            fast= fast.next.next
        hs=None
        currHalf=slow.next
        slow.next=None
        while currHalf is not None:
            temp=currHalf.next
            currHalf.next=hs
            hs=currHalf
            currHalf=temp
        q=hs  
    
        while q is not None:
            cq=q
            cp=p
            ans.next=cq
            ans=ans.next
            q=q.next
            ans.next=cp
            ans=ans.next
            p=p.next
        

       
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length=0
        curr=head
        ans=head
        while curr:
            length+=1
            curr=curr.next
        nf=length-n+1
        i=1
        node=ans
        prev=None
        if nf==1:
            return ans.next
        while i<nf:
            prev=node
            node=node.next
            i+=1
        prev.next=node.next
        return ans
        
        
        





        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy=ListNode(0,head)
        prevGroup=dummy

        while True:
            kth=self.getkth(prevGroup,k)
            if kth is None:
                return dummy.next
            groupNext=kth.next
            prev=groupNext
            curr=prevGroup.next
            while curr!=groupNext:
                next=curr.next
                curr.next=prev
                prev=curr
                curr=next
            temp=prevGroup.next
            prevGroup.next=kth
            prevGroup=temp
    

    def getkth(self,curr,k):
        while curr and k>0:
            curr=curr.next
            k-=1
        return curr
        
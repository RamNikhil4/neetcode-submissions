# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        if list1.val<=list2.val:
            head=list1
            p=list1.next
            q=list2
        else :
            head=list2
            q=list2.next
            p=list1
        tail=head
        while p and q:
            if p.val<=q.val:
                tail.next=p
                p=p.next
            else :
                tail.next=q
                q=q.next
            tail=tail.next
        if p:
            tail.next=p
        else:
            tail.next=q
        return head
        
    
        
        
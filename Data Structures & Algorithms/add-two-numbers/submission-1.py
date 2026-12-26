# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        p=l1
        q=l2

        carry=0
        h=0
        if p.val+q.val >=10:
            h=(p.val+q.val)%10
            carry =(p.val+q.val)//10
        else :
            h=p.val+q.val
        ans=ListNode(h)
        tail=ans
        print(tail.val)
        p=p.next
        q=q.next
        while p or q:
            if p is None:
                r=q.val+carry
                q=q.next
            elif q is None:
                r=p.val+carry
                p=p.next
            else:
                r=p.val+q.val+carry
                p=p.next
                q=q.next
            node=ListNode(r%10)
            carry=r//10
            tail.next=node
            tail=tail.next
        if carry>0:
            cnode=ListNode(carry)
            tail.next=cnode
        return ans


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head

        # if n == 1:
        #     return head.next
        N = 0
        while curr:
            curr = curr.next
            N += 1

        # if N==n:
        #     return curr
        
        rem = N - n 
        if rem == 0:
            return head.next
            
        curr = head

        for i in range(N-1):
            # print("______")
            # print(curr)
            # print(curr.val)
            if (i+1) == rem:
                curr.next = curr.next.next
                break
            curr = curr.next

        return head
        
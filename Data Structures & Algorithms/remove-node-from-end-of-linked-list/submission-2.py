# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # to remove the nth node 
        # we start from the beginning , and then count our steps and stop at that index 
        # then break the link by connecting the current node and its next next node 

        # this is wrong , we must remove the nth node from the end 
        # so we can do fast and slow pointer but fast and slow have a difference of n nodes 
        # so when fast reaches the end 
        # slow pointer is before the nth node 

        if not head:
            return None 

        dummy = ListNode()
        dummy.next = head 
        fast = dummy 
        slow = dummy 

        while fast.next != None and n >0:
            fast = fast.next 
            n -= 1  

        while fast.next:
            fast = fast.next 
            slow = slow.next 

        slow.next = slow.next.next 

        return dummy.next
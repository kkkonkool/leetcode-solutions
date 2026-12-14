# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        """
        :type head: ListNode
        :rtype: bool
        """
        
        curr = head
        seen = set()
        while curr != None:
            seen.add(curr)
            if curr.next in seen:
                return True
            curr = curr.next
        return False
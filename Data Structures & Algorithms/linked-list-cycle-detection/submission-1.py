# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        curr = head
        while curr:
            if not curr.next:
                return False
            if curr.val not in seen: 
                seen.add(curr.val)
                curr = curr.next
            else:
                return True
        return False
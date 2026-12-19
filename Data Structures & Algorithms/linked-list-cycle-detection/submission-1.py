# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=, NoDefault0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        index = 1001
        while head is not None:
            if 1000 < head.val < index:
                return True
            head.val = index
            index += 1
            head = head.next
        return False
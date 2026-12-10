# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            nxt = curr.next  # 1. Save the next node before breaking the link
            curr.next = prev # 2. Reverse the current node's pointer
            prev = curr      # 3. Advance prev forward
            curr = nxt       # 4. Advance curr forward

        return prev
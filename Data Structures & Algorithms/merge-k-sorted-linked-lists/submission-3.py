# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = tail = ListNode(0)

        for i, node in enumerate(lists):
            if not node:
                continue
            heap.append((node.val, i))
        
        heapq.heapify(heap)
        while heap:
            #find min node val and its index
            minn, min_idx = heapq.heappop(heap)

            tail.next = lists[min_idx]
            lists[min_idx] = lists[min_idx].next
            tail = tail.next  
            if lists[min_idx]: 
                heapq.heappush(heap, (lists[min_idx].val, min_idx))
        return dummy.next



# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        q = deque([root])

        while q:
            rightSide = None
            for i in range(len(q)):
                cur = q.popleft()
                #if the node is the last node in the queue then append to ans
                if cur:
                    rightSide = cur
                    q.append(cur.left)
                    q.append(cur.right)
            if rightSide:
                ans.append(rightSide.val)
        return ans

                   






"""Binary tree exercises."""
from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val: int, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder(root: Optional[TreeNode]) -> List[int]:
    """In-order traversal."""
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


def preorder(root: Optional[TreeNode]) -> List[int]:
    """Pre-order traversal."""
    if not root:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)


def postorder(root: Optional[TreeNode]) -> List[int]:
    """Post-order traversal."""
    if not root:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """BFS level-order traversal."""
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def max_depth(root: Optional[TreeNode]) -> int:
    """Maximum depth of binary tree."""
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """Check if tree is a valid BST."""
    def check(node, lo=float("-inf"), hi=float("inf")):
        if not node:
            return True
        if node.val <= lo or node.val >= hi:
            return False
        return check(node.left, lo, node.val) and check(node.right, node.val, hi)
    return check(root)

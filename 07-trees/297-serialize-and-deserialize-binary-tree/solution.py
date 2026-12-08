from typing import Optional

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Codec:

  def serialize(self, root: Optional[TreeNode]) -> str:
    res = []

    def dfs(node: Optional[TreeNode]) -> None:
      if not node:
        res.append("N")
        return
      res.append(str(node.val))
      dfs(node.left)
      dfs(node.right)

    dfs(root)
    return ",".join(res)

  def deserialize(self, data: str) -> Optional[TreeNode]:
    vals = iter(data.split(","))

    def dfs() -> Optional[TreeNode]:
      val = next(vals)
      if val == "N":
        return None
      node = TreeNode(int(val))
      node.left = dfs()
      node.right = dfs()
      return node

    return dfs()

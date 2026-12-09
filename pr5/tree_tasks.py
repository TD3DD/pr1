from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==========================================
# 1. Те саме дерево
# ==========================================
def isSameTree(p: TreeNode, q: TreeNode) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)


# ==========================================
# 2. Симетричне дерево
# ==========================================
def isSymmetric(root: TreeNode) -> bool:
    def is_mirror(t1: TreeNode, t2: TreeNode) -> bool:
        if not t1 and not t2:
            return True
        if not t1 or not t2 or t1.val != t2.val:
            return False
        return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)

    return is_mirror(root, root) if root else True


# ==========================================
# 3. Інвертувати бінарне дерево
# ==========================================
def invertTree(root: TreeNode) -> TreeNode:
    if not root:
        return None
    root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root


# ==========================================
# 4. K-й найменший елемент у BST
# ==========================================
def kthSmallest(root: TreeNode, k: int) -> int:
    stack = []
    curr = root
    count = 0

    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        count += 1
        if count == k:
            return curr.val
        curr = curr.right

    return -1


# ==========================================
# 5. Серіалізація та десеріалізація бінарного дерева
# ==========================================
class Codec:
    def serialize(self, root: TreeNode) -> str:
        if not root:
            return ""
        res = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                res.append("null")
        return ",".join(res)

    def deserialize(self, data: str) -> TreeNode:
        if not data:
            return None
        vals = data.split(",")
        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1

        while queue and i < len(vals):
            node = queue.popleft()
            if vals[i] != "null":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1
            if i < len(vals) and vals[i] != "null":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1

        return root


# ==========================================
# 6. Двійкове дерево: Максимальна сума шляху
# ==========================================
def maxPathSum(root: TreeNode) -> int:
    max_sum = float("-inf")

    def dfs(node: TreeNode) -> int:
        nonlocal max_sum
        if not node:
            return 0
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        current_path_sum = node.val + left_gain + right_gain
        max_sum = max(max_sum, current_path_sum)
        return node.val + max(left_gain, right_gain)

    dfs(root)
    return max_sum


# ==========================================
# 7. Камери бінарного дерева
# ==========================================
def minCameraCover(root: TreeNode) -> int:
    # 0 = не покритий, 1 = покритий камерою, 2 = покритий сусідньою камерою
    cameras = 0

    def dfs(node: TreeNode) -> int:
        nonlocal cameras
        if not node:
            return 2

        left = dfs(node.left)
        right = dfs(node.right)

        if left == 0 or right == 0:
            cameras += 1
            return 1
        if left == 1 or right == 1:
            return 2
        return 0

    if dfs(root) == 0:
        cameras += 1

    return cameras


# ==========================================
# 8. Вертикальний обхід бінарного дерева
# ==========================================
def verticalTraversal(root: TreeNode) -> list[list[int]]:
    if not root:
        return []

    nodes = []  # (col, row, val)
    queue = deque([(root, 0, 0)])

    while queue:
        node, row, col = queue.popleft()
        nodes.append((col, row, node.val))
        if node.left:
            queue.append((node.left, row + 1, col - 1))
        if node.right:
            queue.append((node.right, row + 1, col + 1))

    nodes.sort(key=lambda x: (x[0], x[1], x[2]))

    grouped = defaultdict(list)
    for col, _, val in nodes:
        grouped[col].append(val)

    return [grouped[col] for col in sorted(grouped.keys())]


# ==========================================
# 9. Відновити дерево після попереднього обходу (Preorder)
# ==========================================
def recoverFromPreorder(traversal: str) -> TreeNode:
    stack = []
    i = 0
    n = len(traversal)

    while i < n:
        depth = 0
        while i < n and traversal[i] == "-":
            depth += 1
            i += 1

        val = 0
        while i < n and traversal[i].isdigit():
            val = val * 10 + int(traversal[i])
            i += 1

        node = TreeNode(val)

        while len(stack) > depth:
            stack.pop()

        if stack:
            parent = stack[-1]
            if not parent.left:
                parent.left = node
            else:
                parent.right = node

        stack.append(node)

    return stack[0] if stack else None


# ==========================================
# Блок для локального тестування коду
# ==========================================
if __name__ == "__main__":
    def level_order_list(root: TreeNode):
        if not root:
            return []
        res = []
        q = deque([root])
        while q:
            node = q.popleft()
            if node:
                res.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                res.append(None)
        while res and res[-1] is None:
            res.pop()
        return res

    codec = Codec()

    print("--- Завдання 1 ---")
    t1_a = codec.deserialize("1,2,3")
    t1_b = codec.deserialize("1,2,3")
    print("Same tree:", isSameTree(t1_a, t1_b))  # True

    print("\n--- Завдання 2 ---")
    t2 = codec.deserialize("1,2,2,3,4,4,3")
    print("Symmetric:", isSymmetric(t2))  # True

    print("\n--- Завдання 3 ---")
    t3 = codec.deserialize("4,2,7,1,3,6,9")
    print("Inverted:", level_order_list(invertTree(t3)))  # [4, 7, 2, 9, 6, 3, 1]

    print("\n--- Завдання 4 ---")
    t4 = codec.deserialize("5,3,6,2,4,null,null,1")
    print("3rd smallest:", kthSmallest(t4, 3))  # 3

    print("\n--- Завдання 5 ---")
    t5 = codec.deserialize("1,2,3,null,null,4,5")
    ser = codec.serialize(t5)
    print("Serialized:", ser)
    print("Deserialized:", level_order_list(codec.deserialize(ser)))

    print("\n--- Завдання 6 ---")
    t6 = codec.deserialize("-10,9,20,null,null,15,7")
    print("Max path sum:", maxPathSum(t6))  # 42

    print("\n--- Завдання 7 ---")
    t7 = codec.deserialize("0,0,null,0,0")
    print("Min cameras:", minCameraCover(t7))  # 1

    print("\n--- Завдання 8 ---")
    t8 = codec.deserialize("3,9,20,null,null,15,7")
    print("Vertical traversal:", verticalTraversal(t8))  # [[9], [3, 15], [20], [7]]

    print("\n--- Завдання 9 ---")
    t9 = recoverFromPreorder("1-2--3--4-5--6--7")
    print("Recovered tree:", level_order_list(t9))  # [1, 2, 5, 3, 4, 6, 7]
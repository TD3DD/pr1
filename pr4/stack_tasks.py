# Допоміжний клас для 2-го завдання (Бінарне дерево)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==========================================
# 1. Валідні дужки
# ==========================================
def isValid(s: str) -> bool:
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
            
    return len(stack) == 0


# ==========================================
# 2. Обхід бінарного дерева (Inorder Traversal)
# ==========================================
def inorderTraversal(root: TreeNode) -> list[int]:
    result = []
    stack = []
    curr = root
    
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
        
    return result


# ==========================================
# 3. Мінімальний стек
# ==========================================
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


# ==========================================
# 4. Черга з використанням двох стеків
# ==========================================
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def _move(self) -> None:
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

    def pop(self) -> int:
        self._move()
        return self.out_stack.pop()

    def peek(self) -> int:
        self._move()
        return self.out_stack[-1]

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack


# ==========================================
# 5. Декодувати рядок
# ==========================================
def decodeString(s: str) -> str:
    stack = []
    curr_str = ""
    curr_num = 0
    
    for char in s:
        if char.isdigit():
            curr_num = curr_num * 10 + int(char)
        elif char == '[':
            stack.append((curr_str, curr_num))
            curr_str = ""
            curr_num = 0
        elif char == ']':
            prev_str, num = stack.pop()
            curr_str = prev_str + curr_str * num
        else:
            curr_str += char
            
    return curr_str


# ==========================================
# 6. Оцінити зворотну польську нотацію (RPN)
# ==========================================
def evalRPN(tokens: list[str]) -> int:
    stack = []
    
    for token in tokens:
        if token in {"+", "-", "*", "/"}:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                # int(a / b) скорочує дробову частину саме до нуля
                stack.append(int(a / b))
        else:
            stack.append(int(token))
            
    return stack[0]


# ==========================================
# 7. Найдовші дійсні дужки
# ==========================================
def longestValidParentheses(s: str) -> int:
    stack = [-1]
    max_len = 0
    
    for i, char in enumerate(s):
        if char == '(':
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)
            else:
                max_len = max(max_len, i - stack[-1])
                
    return max_len


# ==========================================
# Блок для локального тестування коду
# ==========================================
if __name__ == "__main__":
    print("--- Завдання 1 ---")
    print("()[]{} ->", isValid("()[]{}"))   # True
    print("(] ->", isValid("(]"))           # False

    print("\n--- Завдання 2 ---")
    root = TreeNode(1, None, TreeNode(2, TreeNode(3)))
    print("Inorder:", inorderTraversal(root))  # [1, 3, 2]

    print("\n--- Завдання 3 ---")
    minStack = MinStack()
    minStack.push(-2)
    minStack.push(0)
    minStack.push(-3)
    print("getMin:", minStack.getMin())     # -3
    minStack.pop()
    print("top:", minStack.top())           # 0
    print("getMin:", minStack.getMin())     # -2

    print("\n--- Завдання 4 ---")
    q = MyQueue()
    q.push(1)
    q.push(2)
    print("peek:", q.peek())                # 1
    print("pop:", q.pop())                  # 1
    print("empty:", q.empty())              # False

    print("\n--- Завдання 5 ---")
    print("3[a2[c]] ->", decodeString("3[a2[c]]"))  # accaccacc

    print("\n--- Завдання 6 ---")
    tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
    print("RPN:", evalRPN(tokens))          # 22

    print("\n--- Завдання 7 ---")
    print(")()()) ->", longestValidParentheses(")()())"))  # 4
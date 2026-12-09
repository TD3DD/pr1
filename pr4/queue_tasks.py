from collections import Counter, deque


# ==========================================
# 1. Перший унікальний символ у рядку
# ==========================================
def firstUniqChar(s: str) -> int:
    counts = Counter(s)
    queue = deque()

    for i, char in enumerate(s):
        if counts[char] == 1:
            queue.append(i)

    return queue[0] if queue else -1


# ==========================================
# 2. Реалізація стека за допомогою черг
# ==========================================
class MyStack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.popleft())
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return len(self.q1) == 0


# ==========================================
# 3. Кількість останніх викликів
# ==========================================
class RecentCounter:
    def __init__(self):
        self.requests = deque()

    def ping(self, t: int) -> int:
        self.requests.append(t)
        while self.requests and self.requests[0] < t - 3000:
            self.requests.popleft()
        return len(self.requests)


# ==========================================
# 3*. Дизайн замкнутої двобічної черги (Deque)
# ==========================================
class MyCircularDeque:
    def __init__(self, k: int):
        self.capacity = k
        self.data = [0] * k
        self.front = 0
        self.size = 0

    def _rear_index(self) -> int:
        return (self.front + self.size - 1) % self.capacity

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.front = (self.front - 1 + self.capacity) % self.capacity
        self.data[self.front] = value
        self.size += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        rear = (self.front + self.size) % self.capacity
        self.data[rear] = value
        self.size += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.size -= 1
        return True

    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[self.front]

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[self._rear_index()]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


# ==========================================
# 4. Дизайн замкнутої черги
# ==========================================
class MyCircularQueue:
    def __init__(self, k: int):
        self.capacity = k
        self.data = [0] * k
        self.front = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        rear = (self.front + self.size) % self.capacity
        self.data[rear] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[self.front]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        rear = (self.front + self.size - 1) % self.capacity
        return self.data[rear]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


# ==========================================
# 5. Штампування послідовності
# ==========================================
def movesToStamp(stamp: str, target: str) -> list[int]:
    m, n = len(stamp), len(target)
    s = list(target)
    visited = [False] * n
    res = []
    total_stamped = 0
    queue = deque()

    # Для кожного вікна довжини m зберігаємо збіги та незбіги
    windows = []
    for i in range(n - m + 1):
        matched = set()
        mismatched = set()
        for j in range(m):
            if s[i + j] == stamp[j]:
                matched.add(i + j)
            else:
                mismatched.add(i + j)
        windows.append((matched, mismatched))
        if not mismatched:
            res.append(i)
            for idx in matched:
                if not visited[idx]:
                    visited[idx] = True
                    total_stamped += 1
                    queue.append(idx)

    while queue:
        idx = queue.popleft()
        start = max(0, idx - m + 1)
        end = min(n - m, idx)
        for i in range(start, end + 1):
            matched, mismatched = windows[i]
            if idx in mismatched:
                mismatched.remove(idx)
                if not mismatched:
                    res.append(i)
                    for pos in matched:
                        if not visited[pos]:
                            visited[pos] = True
                            total_stamped += 1
                            queue.append(pos)

    return res[::-1] if total_stamped == n else []


# ==========================================
# 6. Максимум плаваючого вікна
# ==========================================
def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    dq = deque()  # зберігає індекси у порядку спадання значень nums
    result = []

    for i, num in enumerate(nums):
        # Видаляємо індекси, що вийшли за межі вікна
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Підтримуємо спадний порядок елементів у деку
        while dq and nums[dq[-1]] < num:
            dq.pop()

        dq.append(i)

        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ==========================================
# 7. Обмежена сума підпослідовності
# ==========================================
def constrainedSubsetSum(nums: list[int], k: int) -> int:
    n = len(nums)
    dp = [0] * n
    dq = deque()  # монотонно спадна черга індексів для dp
    ans = nums[0]

    for i in range(n):
        while dq and dq[0] < i - k:
            dq.popleft()

        best_prev = max(0, dp[dq[0]]) if dq else 0
        dp[i] = nums[i] + best_prev
        ans = max(ans, dp[i])

        while dq and dp[dq[-1]] <= dp[i]:
            dq.pop()
        dq.append(i)

    return ans


# ==========================================
# Блок для локального тестування коду
# ==========================================
if __name__ == "__main__":
    print("--- Завдання 1 ---")
    print("loveleopard ->", firstUniqChar("loveleopard"))  # 2

    print("\n--- Завдання 2 ---")
    st = MyStack()
    st.push(1)
    st.push(2)
    print("top:", st.top(), "pop:", st.pop(), "empty:", st.empty())  # 2, 2, False

    print("\n--- Завдання 3 (RecentCounter) ---")
    rc = RecentCounter()
    print([rc.ping(t) for t in [1, 100, 3001, 3002]])  # [1, 2, 3, 3]

    print("\n--- Завдання 3* (MyCircularDeque) ---")
    cdq = MyCircularDeque(3)
    print(
        cdq.insertLast(1),
        cdq.insertLast(2),
        cdq.insertFront(3),
        cdq.insertFront(4),
        cdq.getRear(),
        cdq.isFull(),
        cdq.deleteLast(),
        cdq.insertFront(4),
        cdq.getFront(),
    )  # True True True False 2 True True True 4

    print("\n--- Завдання 4 (MyCircularQueue) ---")
    cq = MyCircularQueue(3)
    print(
        cq.enQueue(1),
        cq.enQueue(2),
        cq.enQueue(3),
        cq.enQueue(4),
        cq.Rear(),
        cq.isFull(),
        cq.deQueue(),
        cq.enQueue(4),
        cq.Rear(),
    )  # True True True False 3 True True True 4

    print("\n--- Завдання 5 ---")
    print("abc / ababc ->", movesToStamp("abc", "ababc"))  # [0, 2]

    print("\n--- Завдання 6 ---")
    print(maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3))  # [3, 3, 5, 5, 6, 7]

    print("\n--- Завдання 7 ---")
    print(constrainedSubsetSum([10, 2, -10, 5, 20], 2))  # 37
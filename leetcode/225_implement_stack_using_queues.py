# !code: 225, !difficulty: easy, !from: https://leetcode.com/problems/implement-stack-using-queues, https://neetcode.io/problems/implement-stack-using-queues

'''Problem:
Implement a last-in-first-out (LIFO) stack using only two queues.
The implemented stack should support all the functions of a normal stack (push, top, pop, and empty).

Implement the MyStack class:
- void push(int x): pushes element x to the top of the stack.
- int pop(): removes the element on the top of the stack and returns it.
- int top(): returns the element on the top of the stack.
- boolean empty(): returns true if the stack is empty, false otherwise.

Notes:
- You must use only standard operations of a queue, which means that only push to back, peek/pop from front, size and is empty operations are valid.
- Depending on your language, the queue may not be supported natively. You may simulate a queue using a list or deque (double-ended queue) as long as you use only a queue's standard operations.

Constraints:
- 1 <= x <= 9
- At most 100 calls will be made to push, pop, top, and empty
- All the calls to pop and top are valid

Input:
    ["MyStack", "push", "push", "top", "pop", "empty"]
    [[], [1], [2], [], [], []]
Output: [null, null, null, 2, 2, false]
Explanation:
MyStack myStack = new MyStack();
myStack.push(1);
myStack.push(2);
myStack.top(); // return 2
myStack.pop(); // return 2
myStack.empty(); // return False
'''

# solution one using one queue
# Complexity:
# Time:
# - push: O(n) time - where n is the number of elements in the stack
# - pop: O(1) time
# - top: O(1) time
# - empty: O(1) time
# O(n) space - where n is the number of elements in the stack
from collections import deque

class MyStack:
    def __init__(self):
        self.q1 = deque()

    def push(self, x: int) -> None:
        length = len(self.q1)

        self.q1.append(x)

        # cycle the queue to move the newly added element to the front
        # given q1 = [1, 2, 3] and x = 4
        # after appending x, q1 = [1, 2, 3, 4]
        # now, we need to rotate the queue to bring 4 to the front:
        # - 1st iteration: q1 = [2, 3, 4, 1]
        # - 2nd iteration: q1 = [3, 4, 1, 2]
        # - 3rd iteration: q1 = [4, 1, 2, 3]
        for _ in range(length):
            self.q1.append(self.q1.popleft())

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return len(self.q1) < 1

# solution two using two queues with expensive push operation but fast pop and top operations
# Complexity:
# Time:
# - push: O(n) time - where n is the number of elements in the stack
# - pop: O(1) time
# - top: O(1) time
# - empty: O(1) time
# O(n) space - where n is the number of elements in the stack
from collections import deque

class MyStack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        # append to q2 first as q2 should always bew empty at this point
        self.q2.append(x)

        # append all elements from q1 to q2 so that the new element is at the front of q2
        while self.q1:
            self.q2.append(self.q1.popleft())

        # swap q1 and q2 so that q2 is empty again
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        # top element is always at the front of q1
        return self.q1[0]

    def empty(self) -> bool:
        return len(self.q1) == 0

# solution three using two queues with expensive pop and top operations but fast push operation
# Complexity:
# Time:
# - push: O(1) time
# - pop: O(n) time - where n is the number of elements in the stack
# - top: O(n) time - where n is the number of elements in the stack
# - empty: O(1) time
# O(n) space - where n is the number of elements in the stack
from collections import deque

class MyStack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q1.append(x)

    def pop(self) -> int:
        # move all elements except the last one to q2
        while len(self.q1) > 1:
            self.q2.append(self.q1.popleft())

        # save the last element to return it later
        val = self.q1.popleft()

        # move all elements back to q1
        while self.q2:
            self.q1.append(self.q2.popleft())

        return val

    def top(self) -> int:
        # pop the last element
        val = self.pop()
        # push it back to the stack as top() does not remove the element
        self.q1.append(val)

        return val

    def empty(self) -> bool:
        return len(self.q1) < 1
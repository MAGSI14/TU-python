from collections import deque
#LIFO
stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print(stack)
print(stack.pop())
print(stack)
#FIFO
queue = deque()
queue.append(1)
queue.appendleft(2)
queue.append(3)
print(queue.popleft())
print(queue.pop())


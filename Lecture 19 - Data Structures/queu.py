from queue import Queue

q = Queue(3)

# q.put(10)
# q.put(5)
# q.put(15)

# print(q.qsize())
# print(q.empty())
# print(q.full())
# q.put_nowait(15)
# q.put(15)
#
# print(q.get())
# print(q.get())
# print(q.get())
# print(q.get_nowait())
# print(q.empty())



from collections import deque

d = deque(maxlen=3)

# d.append(10)
# d.append(20)
# d.append(30)
#
# print(d.popleft())
# print(d.popleft())
# print(d.popleft())

d.appendleft(10)
d.appendleft(20)
d.appendleft(30)

print(d.pop())
print(d.pop())
print(d.pop())
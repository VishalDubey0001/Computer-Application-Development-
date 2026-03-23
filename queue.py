#queue

queue = []

# Enqueue (add)
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

# Dequeue (remove)
queue.pop(0)

print("After Dequeue:", queue)

# Front element

print("Front:", queue[0])

queue = []

def enqueue(item):
    queue.append(item)

def dequeue():
    if not is_empty():
        return queue.pop(0)
    else:
        return "Queue Underflow"

def front():
    if not is_empty():
        return queue[0]
    else:
        return "Empty Queue"

def is_empty():
    return len(queue) == 0

enqueue(10)
enqueue(20)
enqueue(30)

print(dequeue())
print(front())
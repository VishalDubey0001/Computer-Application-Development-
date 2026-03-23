#stack
stack = []

# Push (add)
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# Pop (remove)
stack.pop()

print("After Pop:", stack)

# Peek (top element)
print("Top Element:", stack[-1])

stack = []

def push(item):
    stack.append(item)

def pop():
    if not is_empty():
        return stack.pop()
    else:
        return "Stack Underflow"

def peek():
    if not is_empty():
        return stack[-1]
    else:
        return "Empty Stack"

def is_empty():
    return len(stack) == 0

# Test
push(10)
push(20)
push(30)

print(pop())
print(peek())
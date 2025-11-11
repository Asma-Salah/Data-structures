class QueueUsingStacks:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def enqueue(self, x):
        self.stack1.append(x)

    def dequeue(self):
        if not self.stack2:
            while self.stack1:
                stack1 = self.stack1.pop()
                self.stack2.append(stack1)
        if not self.stack2:
            raise IndexError("Queue is empty")
        return self.stack2.pop()

# Test
q = QueueUsingStacks()
q.enqueue(1)
q.enqueue(2)
print(q.dequeue())  # 1
q.enqueue(3)
print(q.dequeue()) # 2
q.enqueue(4) 
print(q.dequeue())
q.enqueue(7)
print(q.size())

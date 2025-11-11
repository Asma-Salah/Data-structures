class CircularQueue:
    def __init__(self, capacity=8):
        self._cap = max(2, capacity)
        self._data = [None] * self._cap
        self._head = 0
        self._size = 0

    def _resize(self, new_cap):
        a = [None] * new_cap
        for i in range(self._size):
            a[i] = self._data[(self._head + i) % self._cap]
        self._data = a
        self._cap = new_cap
        self._head = 0

    def enqueue(self, val):
        if self._size == self._cap:
            self._resize(self._cap * 2)
        tail = (self._head + self._size) % self._cap
        self._data[tail] = val
        self._size += 1

    def dequeue(self):
        if self._size == 0:
            raise IndexError("dequeue from empty queue")
        val = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._cap
        self._size -= 1
        if 0 < self._size <= self._cap // 4:
            self._resize(max(8, self._cap // 2))
        return val

    def peek(self):
        if self._size == 0:
            raise IndexError("peek from empty queue")
        return self._data[self._head]

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size
    
circular = CircularQueue()
circular.enqueue(10)
circular.enqueue(20)
circular.enqueue(30)
print(circular.dequeue())
print(circular.dequeue())
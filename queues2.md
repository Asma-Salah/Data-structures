#### Queue Implementations (Different Ways to Build One)

There are 3 main ways to implement a Queue:

- Using Array (Circular Buffer)

- Using Linked List

- Using Two Stacks

#### 🌀 A. Queue Using Circular Array (Resizable Circular Buffer)

##### 💡 First — What is a “Circular Array”?

A circular array (or circular buffer) is a fixed-size array that wraps around when it reaches the end.

Think of it like a circle of boxes, not a straight line.
When you fill all boxes and reach the end, instead of creating new boxes, you go back to the start and continue filling the empty boxes at the beginning (if any were freed).
Good for fixed or growing data with frequent operations. And also needs resizing

Example of the idea

Let’s say we have a queue with capacity = 5:

`[ _, _, _, _, _ ] `

(empty at the start)

We’ll use two important variables:

head → index of the front element (where we dequeue from)

tail → index where we insert the new element (where we enqueue)

1️⃣ Enqueue 10

```
[10, _, _, _, _]

 head=0, size=1
```

Added at position 0 (tail = 0).

2️⃣ Enqueue 20

```
[10, 20, _, _, _]
 head=0, size=2


```

Next position = 1.

3️⃣ Dequeue one element

Removes value at head = 0

```
[_, 20, _, _, _]

 head=1, size=1

```

4️⃣ Enqueue 30, 40, 50

```
[_, 20, 30, 40, 50]

head=1, size=4

```

Now tail wraps around!
When the next enqueue happens, it goes back to the start of the array because the array is circular:

```
[60, 20, 30, 40, 50]
head=1, size=5 (full)
```

So instead of shifting everything forward (which would be slow),
we simply use modulo arithmetic to wrap around.

That’s what this code line does:

`tail = (self.\_head + self.\_size) % self.\_cap`

👉 It ensures the index wraps to the start when it passes the last position.

#####⚙️ Why we call it “Resizable Circular Buffer”

If the queue becomes full and we try to add more items,
we resize (usually double the size) and copy all elements in the correct order to the new array.

This makes it resizable — not limited to one size.

EXPLANATION

- class CircularQueue: defines a new class (a blueprint) for creating queue objects.

- **init** → constructor: runs automatically when you create a queue.

- capacity=8 → the starting size of the queue (default is 8).

- self.\_cap → stores the maximum capacity (it ensures at least 2).

- self.\_data → creates a list (array) of size \_cap filled with None.
  Example: [None, None, None, None, None, None, None, None]

- self.\_head → index of the front element (starts at 0).

- self.\_size → number of elements currently inside the queue.

RESIZING A FUNCTION

- a = [None] \* new_cap → creates a new empty array with new_cap size.

- for i in range(self.\_size): → goes through all current elements.

- a[i] = self.\_data[(self._head + i) % self._cap] →
  copies elements in correct order even if queue has wrapped around (circular logic).

- Finally, replace the old \_data with new a.

- Reset \_head = 0 because the front now starts at positiON 0

ENQUEUE OPERATION

- if self.\_size == self.\_cap:
  → if the queue is full, double its size.

- tail = (self.\_head + self.\_size) % self.\_cap
  → calculate where to insert new element (using modulo to wrap around).

- self.\_data[tail] = val
  → place the new value there.

- self.\_size += 1
  → increase count of elements.

Dequeue Operation

- Check if queue is empty → raise error if yes.

- val = self.\_data[self._head] → get the front element.

- self.\_data[self._head] = None → clear the slot.

- Move head forward using (self.\_head + 1) % self.\_cap.

- Reduce size.

- Optionally, shrink capacity if queue becomes too small.

- Return removed value.

Peek & Utility Functions

- peek() → shows the front element without removing it.

- is_empty() → checks if queue has no elements.

- **len**() → allows using len(q) to get the number of items.

#### B. Queue Using Linked List

Here’s a different approach (no fixed capacity):

Explanation:

- A Node holds one element (val) and a pointer (next) to the next node.

- LinkedQueue has:

  - head → points to the front element.

  - tail → points to the last element.

  - \_size → total number of items.

ENQUEUE

- Create a new node.

- If queue not empty → attach it to tail.next.

- Else (empty queue) → this new node is both head and tail.

- Move tail pointer to new node.

- Increment size.

DEQUEUE

- If queue empty → raise error.

- Store value of front node.

- Move head to next node.

- If head becomes None, queue became empty → set tail to None too.

- Decrease size and return value.

PEEK

Returns the front value (does not remove it).

#### 🧮 C. Queue Using Two Stacks

This is a clever trick often asked in interviews.

- Two stacks: s_in for new items, s_out for dequeuing.

ENQUEUE
→ Push new element onto s_in.

DEQUEUE

- If s_out is empty, move all elements from s_in to s_out (reversing order).

- Pop from s_out (oldest element comes out first).

🧩 Helper Function

Moves everything from s_in to s_out to maintain FIFO order.

````

```

```

```

```

```

```
````

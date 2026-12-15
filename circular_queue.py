class CircularQueue:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.head = -1
        self.tail = -1

    def is_full(self):
        return (self.tail + 1) % self.capacity == self.head

    def is_empty(self):
        return self.head == -1

    def enqueue(self, item):
        if self.is_full():
            return False, "Queue is Full!"
        if self.is_empty():
            self.head = 0
            self.tail = 0
        else:
            self.tail = (self.tail + 1) % self.capacity
        self.queue[self.tail] = item
        return True, f"'{item}' added to waiting queue."

    def dequeue(self):
        if self.is_empty():
            return None, "Queue is Empty!"
        removed_item = self.queue[self.head]
        self.queue[self.head] = None
        if self.head == self.tail:
            self.head = -1
            self.tail = -1
        else:
            self.head = (self.head + 1) % self.capacity
        return removed_item, f"'{removed_item}' removed from waiting queue."

    def get_all(self):
        if self.is_empty():
            return []
        if self.tail >= self.head:
            return [self.queue[i] for i in range(self.head, self.tail + 1)]
        else:
            return [self.queue[i] for i in range(self.head, self.capacity)] + \
                   [self.queue[i] for i in range(0, self.tail + 1)]
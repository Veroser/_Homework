class MemoryManager:
    def __init__(self, max_heap_size):
        self.max_heap_size = max_heap_size
        self.heap_used = 0
        self.allocations = {}
        self.next_id = 1

    def allocate(self, size):
        if self.heap_used + size > self.max_heap_size:
            raise MemoryError("Недостаточно памяти в куче!")
        self.heap_used += size
        pointer_id = self.next_id
        self.allocations[pointer_id] = size
        self.next_id += 1
        return pointer_id

    def free(self, pointer_id):
        if pointer_id not in self.allocations:
            return False
        size = self.allocations[pointer_id]
        self.heap_used -= size
        del self.allocations[pointer_id]
        return True

    def get_status(self):
        return {
            "max_heap": self.max_heap_size,
            "used": self.heap_used,
            "free": self.max_heap_size - self.heap_used,
            "active_pointers": len(self.allocations)
        }

    def find_leaks(self):
        return list(self.allocations.keys())

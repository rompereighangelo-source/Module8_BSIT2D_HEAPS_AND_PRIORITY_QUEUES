class MinHeap:
    """Array-based min-heap (0-based indexing)."""

    def __init__(self, items=None):
        self.h = []
        if items:
            self.h = list(items)
            for i in range(len(self.h) // 2 - 1, -1, -1):  # build-heap, O(n)
                self._sift_down(i)

    def size(self):
        return len(self.h)

    def peek(self):
        if not self.h:
            raise IndexError("peek from empty heap")
        return self.h[0]

    def insert(self, value):
        self.h.append(value)
        self._sift_up(len(self.h) - 1)

    def extract(self):
        if not self.h:
            raise IndexError("extract from empty heap")
        min_val = self.h[0]
        last = self.h.pop()
        if self.h:
            self.h[0] = last
            self._sift_down(0)
        return min_val

    def _sift_up(self, i):
        while i > 0:
            p = (i - 1) // 2
            if self.h[p] <= self.h[i]:
                break
            self.h[p], self.h[i] = self.h[i], self.h[p]
            i = p

    def _sift_down(self, i):
        n = len(self.h)
        while True:
            s, l, r = i, 2 * i + 1, 2 * i + 2
            if l < n and self.h[l] < self.h[s]:
                s = l
            if r < n and self.h[r] < self.h[s]:
                s = r
            if s == i:
                break
            self.h[i], self.h[s] = self.h[s], self.h[i]
            i = s


if __name__ == "__main__":
    heap = MinHeap()
    for x in [5, 9, 11, 14, 19, 17, 18, 13]:
        heap.insert(x)
    print([heap.extract() for _ in range(heap.size())])

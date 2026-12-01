from min_heap import MinHeap


def kth_largest(nums, k):
    """kth largest using a min-heap of size k, O(n log k)."""
    if k < 1 or k > len(nums):
        raise ValueError("k out of range")
    heap = MinHeap()
    for x in nums:
        if heap.size() < k:
            heap.insert(x)
        elif x > heap.peek():
            heap.extract()
            heap.insert(x)
    return heap.peek()


if __name__ == "__main__":
    data = [7, 2, 9, 4, 15, 6]
    print(kth_largest(data, 3), sorted(data, reverse=True)[2])
  

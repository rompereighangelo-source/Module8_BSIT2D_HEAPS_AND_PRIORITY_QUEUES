from max_heap import MaxHeap


def heap_sort(arr):
    """Return a sorted (ascending) copy using a max-heap."""
    heap = MaxHeap(arr)              # build-heap, O(n)
    result = [None] * heap.size()
    for i in range(len(result) - 1, -1, -1):
        result[i] = heap.extract()   # largest goes to the end
    return result


if __name__ == "__main__":
    for case in ([4, 10, 3, 5, 1], [1, 2, 3, 4], [4, 3, 2, 1], [3, 1, 3, 2, 1], []):
        print(case, "->", heap_sort(case))
      

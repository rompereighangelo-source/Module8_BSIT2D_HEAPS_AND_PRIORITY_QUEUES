from min_heap import MinHeap


def merge_k_sorted(arrays):
    """Merge sorted arrays with a min-heap of (value, array index, position)."""
    heap = MinHeap()
    for a, arr in enumerate(arrays):
        if arr:
            heap.insert((arr[0], a, 0))
    out = []
    while heap.size():
        value, a, pos = heap.extract()
        out.append(value)
        if pos + 1 < len(arrays[a]):
            heap.insert((arrays[a][pos + 1], a, pos + 1))
    return out


if __name__ == "__main__":
    print(merge_k_sorted([[1, 5, 9], [2, 6], [0, 12]]))
      

import random
from min_heap import MinHeap
from max_heap import MaxHeap
from heap_sort import heap_sort
from kth_largest import kth_largest
from merge_k import merge_k_sorted
from scheduler import run_scheduler

DATA = [5, 9, 11, 14, 19, 17, 18, 13]


def drain(h):
    return [h.extract() for _ in range(h.size())]


def test_min_heap():
    h = MinHeap()
    for x in DATA:
        h.insert(x)
    assert drain(h) == [5, 9, 11, 13, 14, 17, 18, 19]


def test_max_heap():
    h = MaxHeap()
    for x in DATA:
        h.insert(x)
    assert drain(h) == [19, 18, 17, 14, 13, 11, 9, 5]


def raises(exc, fn, *args):
    try:
        fn(*args)
    except exc:
        return True
    return False


def test_edge_cases():
    for H in (MinHeap, MaxHeap):
        check_edge(H)


def check_edge(H):
    h = H()
    assert raises(IndexError, h.extract)
    assert raises(IndexError, h.peek)
    h.insert(7)
    assert h.peek() == 7 and h.size() == 1
    assert h.extract() == 7 and h.size() == 0
    for x in [2, 2, 1, 1]:
        h.insert(x)
    assert drain(h) == sorted([2, 2, 1, 1], reverse=(H is MaxHeap))


def test_random_heaps():
    nums = [random.randint(-50, 50) for _ in range(200)]
    mn, mx = MinHeap(), MaxHeap()
    for x in nums:
        mn.insert(x)
        mx.insert(x)
    assert drain(mn) == sorted(nums)
    assert drain(mx) == sorted(nums, reverse=True)


def test_heap_sort():
    for case in ([4, 10, 3, 5, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [3, 1, 3, 2, 1], [], [9]):
        assert heap_sort(case) == sorted(case)
    nums = [random.randint(0, 1000) for _ in range(300)]
    assert heap_sort(nums) == sorted(nums)


def test_kth_largest():
    assert kth_largest([7, 2, 9, 4, 15, 6], 3) == 7
    assert kth_largest([5], 1) == 5
    assert kth_largest([4, 4, 4, 1], 2) == 4
    for _ in range(50):
        nums = [random.randint(0, 100) for _ in range(random.randint(1, 60))]
        k = random.randint(1, len(nums))
        assert kth_largest(nums, k) == sorted(nums, reverse=True)[k - 1]
    assert raises(ValueError, kth_largest, [], 1)


def test_merge_k():
    assert merge_k_sorted([[1, 5, 9], [2, 6], [0, 12]]) == [0, 1, 2, 5, 6, 9, 12]
    assert merge_k_sorted([]) == []
    assert merge_k_sorted([[], [1], []]) == [1]
    assert merge_k_sorted([[1, 1], [1]]) == [1, 1, 1]
    arrays = [sorted(random.randint(0, 99) for _ in range(random.randint(0, 20))) for _ in range(5)]
    assert merge_k_sorted(arrays) == sorted(x for a in arrays for x in a)


def test_scheduler():
    jobs = [("backup", 2), ("print", 3), ("email", 5), ("update", 1), ("alert", 5)]
    assert run_scheduler(jobs) == ["email", "alert", "print", "backup", "update"]
    assert run_scheduler([]) == []


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
  

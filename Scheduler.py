from max_heap import MaxHeap


def run_scheduler(jobs):
    """jobs: list of (name, priority). Higher priority released first;
    ties are released in arrival order."""
    heap = MaxHeap()
    for order, (name, priority) in enumerate(jobs):
        heap.insert((priority, -order, name))
    released = []
    step = 1
    while heap.size():
        priority, _, name = heap.extract()
        print(f"Step {step}: release {name} (priority {priority})")
        released.append(name)
        step += 1
    return released


if __name__ == "__main__":
    run_scheduler([("backup", 2), ("print", 3), ("email", 5), ("update", 1), ("alert", 5)])
  

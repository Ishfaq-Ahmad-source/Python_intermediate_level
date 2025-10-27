"""
=========================================================
   PYTHON COLLECTIONS - COMPLETE BEGINNER'S GUIDE
=========================================================
Author: (ISHFAQ AHMAD)
Goal: Learn Python's main collection types step by step.
---------------------------------------------------------
We will cover:
1. List       -> ordered, mutable
2. Tuple      -> ordered, immutable
3. Set        -> unordered, unique items
4. Dict       -> key-value mapping
5. namedtuple -> lightweight immutable record
6. deque      -> double-ended queue
7. Counter    -> frequency counter
8. defaultdict-> dict with default factory
9. OrderedDict-> ordered dictionary with extra methods

At the end, we also build some PRACTICAL examples.
---------------------------------------------------------
"""

# Importing everything we need
from collections import namedtuple, deque, Counter, defaultdict, OrderedDict
from typing import List, Dict, Tuple, Any, Iterable
import math
import random
# ========================================================
# 1) LIST: Ordered, Mutable
def list_examples():
    print("=== LIST EXAMPLES ===")

    numbers = [1, 2, 3, 4, 5]
    print("original:", numbers)

    # Basic operations
    numbers.append(6)               # add item to end
    numbers.insert(0, 0)            # insert at index
    numbers.remove(3)               # remove first occurrence of 3
    popped = numbers.pop()          # remove and return last item
    numbers.extend([7, 8, 9])       # add multiple items

    # List comprehension
    squared = [x * x for x in numbers if x % 2 == 0]

    print("modified:", numbers)
    print("popped item:", popped)
    print("squared even numbers:", squared)

    # Using list as a stack (LIFO)
    stack = []
    stack.append("task1")
    stack.append("task2")
    last = stack.pop()
    print("stack popped:", last)

    # Iterating with index
    for i, val in enumerate(numbers):
        if i >= 5:
            break
        print(f"index {i} -> {val}")
    print()
# ========================================================
# 2) TUPLE: Ordered, Immutable
def tuple_examples():
    print("=== TUPLE EXAMPLES ===")

    pt = (10, 20)   # coordinate pair
    print("point:", pt)

    # tuple unpacking
    a, b = pt
    print("x:", a, "y:", b)

    # tuples as dict keys
    distances = {("A", "B"): 5, ("B", "C"): 7}
    print("distance A->B:", distances[("A", "B")])

    # single element tuple
    single = (42,)
    print("single-element tuple:", single)
    print()
# ========================================================
# 3) SET: Unordered, Unique
def set_examples():
    print("=== SET EXAMPLES ===")

    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}

    print("a:", a)
    print("b:", b)

    # Set operations
    print("union:", a | b)
    print("intersection:", a & b)
    print("difference (a-b):", a - b)
    print("symmetric difference:", a ^ b)

    # Remove duplicates from list
    seq = [1, 2, 2, 3, 4, 4, 4]
    unique = list(set(seq))
    print("unique values:", unique)
    print()
# ========================================================
# 4) DICT: Key-Value Mapping
def dict_examples():
    print("=== DICT EXAMPLES ===")

    student = {
        "name": "Aisha",
        "age": 23,
        "courses": ["math", "cs"]
    }
    print("student:", student)

    # Safe lookup with get()
    gpa = student.get("gpa", "Not found")
    print("gpa:", gpa)

    # Loop through items
    for key, val in student.items():
        print(f"{key} -> {val}")

    # Dictionary comprehension
    square_map = {i: i * i for i in range(6)}
    print("square_map:", square_map)
    print()
# ========================================================
# 5) namedtuple: Lightweight, Immutable Records
Point = namedtuple("Point", ["x", "y"])

def namedtuple_examples():
    print("=== namedtuple EXAMPLES ===")

    p = Point(3, 4)
    print("point p:", p)
    print("p.x:", p.x, "p.y:", p.y)

    def dist(pt: Point) -> float:
        return math.hypot(pt.x, pt.y)

    print("distance from origin:", dist(p))
    print()
# ========================================================
# 6) deque: Double-Ended Queue
def deque_examples():
    print("=== deque EXAMPLES ===")

    d = deque()
    d.append(1)
    d.append(2)
    d.appendleft(0)
    print("deque after appendleft:", d)

    # rotate (shift items)
    d.rotate(1)
    print("rotated right 1:", d)

    # Fixed size queue
    dq_fixed = deque(maxlen=3)
    for i in [10, 20, 30, 40]:
        dq_fixed.append(i)  # drops oldest when full
        print("dq_fixed now:", dq_fixed)
    print()
# ========================================================
# 7) Counter: Frequency Counter
def counter_examples():
    print("=== Counter EXAMPLES ===")

    words = "apple banana apple orange banana apple".split()
    c = Counter(words)
    print("counter:", c)
    print("most common 2:", c.most_common(2))

    c2 = Counter(["apple", "dragonfruit", "apple"])
    print("c + c2:", c + c2)
    print("c - c2:", c - c2)
    print()
# ========================================================
# 8) defaultdict: Auto-Creating Dict
def defaultdict_examples():
    print("=== defaultdict EXAMPLES ===")

    dd = defaultdict(list)
    items = [("a", 1), ("b", 2), ("a", 3)]
    for k, v in items:
        dd[k].append(v)
    print("grouped:", dict(dd))

    # nested defaultdict
    dd2 = defaultdict(lambda: defaultdict(int))
    dd2["outer"]["inner"] += 5
    print("nested defaultdict:", dict(dd2))
    print()
# ========================================================
# 9) OrderedDict: Ordered Mapping
def ordereddict_examples():
    print("=== OrderedDict EXAMPLES ===")

    od = OrderedDict()
    od["first"] = 1
    od["second"] = 2
    od["third"] = 3
    print("ordered keys:", list(od.keys()))

    od.move_to_end("second", last=False)
    print("after moving 'second':", list(od.keys()))
    print()
# ========================================================
# PRACTICAL FUNCTIONS
def top_k_words(text: str, k: int = 3) -> List[Tuple[str, int]]:
    """Return top-k frequent words"""
    words = [w.strip(".,!?;:()[]\"'").lower() for w in text.split()]
    return Counter(words).most_common(k)

def group_by_initial(words: Iterable[str]) -> Dict[str, List[str]]:
    """Group words by their first letter"""
    groups = defaultdict(list)
    for w in words:
        if w:
            groups[w[0].lower()].append(w)
    return groups

def moving_window_average(numbers: List[float], size: int) -> List[float]:
    """Calculate moving averages with window size"""
    if size <= 0:
        raise ValueError("size must be > 0")
    window = deque()
    s = 0.0
    averages = []
    for val in numbers:
        window.append(val)
        s += val
        if len(window) > size:
            s -= window.popleft()
        if len(window) == size:
            averages.append(s / size)
    return averages
# ========================================================
# DEMO RUNNER
def demo_all():
    print("\n>>> RUNNING COLLECTIONS DEMO <<<\n")
    list_examples()
    tuple_examples()
    set_examples()
    dict_examples()
    namedtuple_examples()
    deque_examples()
    counter_examples()
    defaultdict_examples()
    ordereddict_examples()

    print(">>> PRACTICAL DEMOS")
    text = "Apple banana apple ORANGE banana apple grape grape banana"
    print("top 3 words:", top_k_words(text, 3))

    words = ["apple", "apricot", "banana", "berry", "cherry", "almond"]
    print("grouped by initial:", dict(group_by_initial(words)))

    nums = [random.uniform(0, 10) for _ in range(12)]
    print("numbers:", [round(n, 2) for n in nums])
    print("moving average size=3:", [round(x, 2) for x in moving_window_average(nums, 3)])

    print("\nCounter on 'hello world':", Counter("hello world"))
    print("\n>>> DEMO COMPLETE <<<\n")
# ========================================================
# EXTRA UTILITIES
def invert_dict(d: Dict[Any, Any]) -> Dict[Any, List[Any]]:
    """Invert dict: value -> list of keys"""
    inv = defaultdict(list)
    for k, v in d.items():
        inv[v].append(k)
    return dict(inv)

def most_frequent_items(iterable: Iterable[Any], n=5):
    """Return n most common items"""
    return Counter(iterable).most_common(n)
# ========================================================
# MAIN
if __name__ == "__main__":
    demo_all()

    d = {"a": 1, "b": 2, "c": 1}
    print("invert_dict:", invert_dict(d))
    print("most frequent in [1,2,2,3,3,3]:",
          most_frequent_items([1,2,2,3,3,3], n=2))

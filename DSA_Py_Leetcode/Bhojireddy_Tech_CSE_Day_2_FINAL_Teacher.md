# Bhojireddy Tech — CSE Day 2 — FINAL TEACHER (PRIVATE)

16 December 2026 · CSE-B (Part A) · 6 × 60 minutes · Narasimha · Internet Lab WB

> Local material; submit on LeetCode. Method starters are reconstructed rather than verified verbatim against live LeetCode. Use editor-provided methods if different. Source PDF page 2 has ambiguous “6,221,700” queue cell; provisionally mapped to LC 622 + LC 1700.

## Orientation and common foundations

- **Read before coding**: Extract inputs, outputs, bounds, sorted/rotated conditions and in-place requirements.
- **LeetCode Python editor**: Keep the judge class and method header; implement method body. Design problems need every operation method.
- **Choose state**: LIFO → stack; FIFO → queue; next greater → monotonic stack; sorted/boundary → binary search.
- **Trace first**: Predict sample changes to loop state and invariants before writing code.
- **LeetCode submission**: Run locally on LeetCode, fix sample/edge failures and Submit; Accepted checklist is only self-reported.
- **Time/space**: Explain O(n), O(log n), and O(n log answer range), including auxiliary memory.

## Pattern recognition cues

- Matching / nested / undo → stack; LC 20, 1047, 150
- Next greater / warmer → monotonic stack; LC 496, 739
- Oldest / recent / circular capacity → queue; LC 622, 933, 1700
- Sorted / insert / first last → binary boundaries; LC 35, 34
- Rotated / first true / kth missing → binary variants; LC 81,1539
- Min speed/capacity feasible → binary on answer; LC 875,1011

## Six-hour lesson route

### H1 · Stack – Fundamentals

A stack is a pile of plates: push adds on top, pop removes from top. A Python list is a natural stack. Identify what the stack holds before writing code.

**Focus:** LIFO: the most recent unfinished item must be handled first.

**Algorithm:** Scan left to right. Push unfinished items, resolve them when a matching event arrives; for postfix arithmetic pop two operands in order.

**Analogy:** Undo history and nested brackets.

**Timing:**
- 0–7 minutes: Orientation and stack operations
- 7–20 minutes: LC 20: match brackets and submit
- 20–33 minutes: LC 1047: adjacent cancellation and submit
- 33–54 minutes: LC 150: postfix evaluation, trace and submit
- 54–60 minutes: Recap and micro-drill

**Mandatory LC:** 20, 1047, 150
**Competitive syllabus:** 20, 682, 1047
**Medium–advanced syllabus:** 150

**Recap:** What does each stack entry represent? Why does operand order matter for subtraction?

### H2 · Stack – Applications

A monotonic stack avoids looking repeatedly to the right. Store indices when distance matters; store values or pairs for next-greater answers.

**Focus:** Monotonic stacks store unresolved candidates in a useful order.

**Algorithm:** When a new value is greater, repeatedly resolve smaller stack-top candidates. Each index is pushed/popped at most once.

**Analogy:** People wait in a line until a taller person arrives.

**Timing:**
- 0–8 minutes: Monotonic-stack cue and index/value choice
- 8–28 minutes: LC 496: next greater lookup and submit
- 28–53 minutes: LC 739: distances with unresolved indices and submit
- 53–60 minutes: Recap / quick cases

**Mandatory LC:** 496, 739
**Competitive syllabus:** 496, 155, 844
**Medium–advanced syllabus:** 739, 901, 503

**Recap:** When do you store an index versus a value? What does “next” force you to maintain?

### H3 · Queue and Circular Queue

A queue is a service line: oldest item leaves first. deque provides efficient popleft. Circular buffers reuse fixed storage using indices modulo capacity.

**Focus:** FIFO, front/rear operations, and wraparound capacity.

**Algorithm:** For array-based circular queue: front points to first item, size tracks occupancy, rear index=(front+size)%capacity.

**Analogy:** A ring of parking spots that reuses freed positions.

**Timing:**
- 0–9 minutes: FIFO versus LIFO; modulo indexing
- 9–35 minutes: LC 622: design queue and run operation sequence
- 35–53 minutes: LC 1700: count unserved preferences and submit
- 53–60 minutes: Recap / edge cases

**Mandatory LC:** 622, 1700
**Competitive syllabus:** 933, 1700, 622
**Medium–advanced syllabus:** 649, 641

**Recap:** Can you distinguish empty from full? What happens on wraparound?

### H4 · Searching – Linear and Binary Search

Linear search inspects items one by one. Binary search needs a sorted/monotonic property; a boundary-based variant finds insert positions and duplicate ranges.

**Focus:** Sorted order allows you to discard half the candidates.

**Algorithm:** Pick a midpoint, eliminate an impossible half, and maintain a documented interval invariant. Use lower_bound and upper_bound for duplicate ranges.

**Analogy:** Guessing a page in a sorted dictionary.

**Timing:**
- 0–8 minutes: Preconditions: linear vs sorted binary search
- 8–27 minutes: LC 35: first valid insertion boundary and submit
- 27–53 minutes: LC 34: two boundaries and submit
- 53–60 minutes: Recap / empty array

**Mandatory LC:** 35, 34
**Competitive syllabus:** 704, 35, 367
**Medium–advanced syllabus:** 34

**Recap:** Why does sorting matter? What are lower and upper boundaries?

### H5 · Binary Search – Variations

Some problems seek the first True, others compare against an index-dependent expectation, and rotated arrays have a sorted half (even with duplicates).

**Focus:** Search over positions, logical boundaries, and rotated halves.

**Algorithm:** Choose what changes monotonically, then write a safe midpoint and an invariant before narrowing bounds.

**Analogy:** Find the first broken tile in an ordered row.

**Timing:**
- 0–8 minutes: First-true and rotated-search patterns
- 8–30 minutes: LC 1539: missing-count boundary and submit
- 30–54 minutes: LC 81: rotated search with duplicates and submit
- 54–60 minutes: Recap

**Mandatory LC:** 1539, 81
**Competitive syllabus:** 278, 744, 1539
**Medium–advanced syllabus:** 33, 81, 540

**Recap:** Which predicate is monotonic? Why do duplicates weaken a rotated-array decision?

### H6 · Binary Search on Answer

If a capacity/speed works, larger values often work too. Search the smallest feasible answer. Build the feasibility check before writing the binary search.

**Focus:** Convert an optimization into a feasibility test.

**Algorithm:** Set a failing/possible range; choose mid; if feasible keep left half including mid, else increase lower bound.

**Analogy:** Choose the slowest speed that can still meet a deadline.

**Timing:**
- 0–8 minutes: Binary search on answer: feasibility
- 8–30 minutes: LC 875: hours at a speed; submit
- 30–54 minutes: LC 1011: shipping-day simulation; submit
- 54–60 minutes: Wrap-up transfer challenge

**Mandatory LC:** 875, 1011
**Competitive syllabus:** 69, 875
**Medium–advanced syllabus:** 1011, 1482

**Recap:** What is monotonic: indices or feasibility? How do you choose low/high bounds?

## Mandatory LeetCode first

### H1 · LC 20 — Valid Parentheses

**LeetCode:** https://leetcode.com/problems/valid-parentheses/
**Difficulty:** Easy | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Given a string of ()[]{} brackets, return whether every closing bracket matches the most recent unmatched opener.

**Sample:** s="([])" → True; s="([)]" → False

**Recognize:** Nested pairs / most recent unmatched → stack

**Trace:** For "([])": push (, push [, pop [ at ], pop ( at ); empty → True.

**Algorithm plan:** Push openers; on a closer require a matching top and pop; stack must end empty.

**Edge cases:** A closer first; leftover opener; empty string.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def isValid(self, s: str) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What must a closer match? / Store openers in a list; use mapping of closers to openers. / Return false if the stack is empty or top mismatches.

**PRIVATE instructor derivation:** Push openers; on a closer require a matching top and pop; stack must end empty.

**Correctness invariant:** Every element of the stack is an unmatched opener in arrival order.

**Complexity:** O(n) time, O(n) stack space.

**Mistake to catch:** Matching any earlier opener instead of the top.

**Complete solution:**

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {')': '(', ']': '[', '}': '{'}
        for ch in s:
            if ch in matching:
                if not stack or stack.pop() != matching[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def isValid(self, s: str) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 4: `matching = {')': '(', ']': '[', '}': '{'}` — Compute or update the algorithm state; trace the new value on the displayed example.
- 5: `for ch in s:` — Process the next element or candidate. State what remains invariant after each iteration.
- 6: `if ch in matching:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `if not stack or stack.pop() != matching[ch]:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `return False` — Finish with the value or status required by the question. Compare its type to the contract.
- 9: `else:` — Handle the complementary case that did not satisfy the earlier condition.
- 10: `stack.append(ch)` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 11: `return not stack` — Finish with the value or status required by the question. Compare its type to the contract.


### H1 · LC 1047 — Remove All Adjacent Duplicates in String

**LeetCode:** https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/
**Difficulty:** Easy | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Repeatedly delete adjacent equal letters until none remain; output the surviving string.

**Sample:** s="abbaca" → "ca"

**Recognize:** Adjacent cancellations may expose new adjacency → stack

**Trace:** a→a, b→ab, b→a, a→empty, c→c, a→ca.

**Algorithm plan:** For each character pop if same as top; else push; join surviving stack.

**Edge cases:** Empty string; all equal; chain reactions.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def removeDuplicates(self, s: str) -> str:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What can a new character cancel? / Compare with current stack top. / After scan, join the remaining characters.

**PRIVATE instructor derivation:** For each character pop if same as top; else push; join surviving stack.

**Correctness invariant:** Stack equals the fully reduced form of the prefix processed.

**Complexity:** O(n) time, O(n) space.

**Mistake to catch:** Removing one pair only, not processing the resulting adjacency.

**Complete solution:**

```python
class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1] == ch:
                stack.pop()
            else:
                stack.append(ch)
        return ''.join(stack)
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def removeDuplicates(self, s: str) -> str:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 4: `for ch in s:` — Process the next element or candidate. State what remains invariant after each iteration.
- 5: `if stack and stack[-1] == ch:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 6: `stack.pop()` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 7: `else:` — Handle the complementary case that did not satisfy the earlier condition.
- 8: `stack.append(ch)` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 9: `return ''.join(stack)` — Finish with the value or status required by the question. Compare its type to the contract.


### H1 · LC 150 — Evaluate Reverse Polish Notation

**LeetCode:** https://leetcode.com/problems/evaluate-reverse-polish-notation/
**Difficulty:** Medium | **Syllabus:** Mandatory · Medium–advanced

**Question, plain English:** Evaluate postfix tokens. Operators use the previous two stack values; division truncates toward zero.

**Sample:** ["2","1","+","3","*"] → 9

**Recognize:** Postfix expression / previous operands → stack

**Trace:** 2,1 → [2,1]; + → [3]; 3 → [3,3]; * → [9].

**Algorithm plan:** Push numbers. On an operator pop b then a; push a op b.

**Edge cases:** Negative division; subtraction order; single number.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Which two values does an operator consume? / Pop b first and a second. / Use int(a/b) only for small values; for robust integers use sign and abs division.

**PRIVATE instructor derivation:** Push numbers. On an operator pop b then a; push a op b.

**Correctness invariant:** Stack contains the values of already evaluated postfix subexpressions.

**Complexity:** O(n) time, O(n) space.

**Mistake to catch:** Popping operands in wrong order or using floor // for negative division.

**Complete solution:**

```python
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ('+', '-', '*', '/'):
                stack.append(int(token))
                continue
            b, a = stack.pop(), stack.pop()
            if token == '+': value = a + b
            elif token == '-': value = a - b
            elif token == '*': value = a * b
            else:
                quotient = abs(a) // abs(b)
                value = -quotient if (a < 0) != (b < 0) else quotient
            stack.append(value)
        return stack[-1]
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def evalRPN(self, tokens: List[str]) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 4: `for token in tokens:` — Process the next element or candidate. State what remains invariant after each iteration.
- 5: `if token not in ('+', '-', '*', '/'):` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 6: `stack.append(int(token))` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 7: `continue` — Skip the rest of this iteration after handling this case.
- 8: `b, a = stack.pop(), stack.pop()` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 9: `if token == '+': value = a + b` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 10: `elif token == '-': value = a - b` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 11: `elif token == '*': value = a * b` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 12: `else:` — Handle the complementary case that did not satisfy the earlier condition.
- 13: `quotient = abs(a) // abs(b)` — Compute or update the algorithm state; trace the new value on the displayed example.
- 14: `value = -quotient if (a < 0) != (b < 0) else quotient` — Compute or update the algorithm state; trace the new value on the displayed example.
- 15: `stack.append(value)` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 16: `return stack[-1]` — Finish with the value or status required by the question. Compare its type to the contract.


### H2 · LC 496 — Next Greater Element I

**LeetCode:** https://leetcode.com/problems/next-greater-element-i/
**Difficulty:** Easy | **Syllabus:** Mandatory · Competitive

**Question, plain English:** For each value from nums1, find its first greater value to the right in nums2, or -1. Values are unique.

**Sample:** nums1=[4,1,2], nums2=[1,3,4,2] → [-1,3,-1]

**Recognize:** Next greater to right → monotonic decreasing stack

**Trace:** nums2 1 push; 3 resolves 1→3; 4 resolves 3→4; 2 remains.

**Algorithm plan:** Scan nums2; when x exceeds stack top, map popped value to x; look up nums1.

**Edge cases:** No greater value; last element; nums1 subset.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What do unresolved values need? / Keep decreasing stack of values in nums2. / Create a next-greater map; then answer nums1.

**PRIVATE instructor derivation:** Scan nums2; when x exceeds stack top, map popped value to x; look up nums1.

**Correctness invariant:** Every stacked value has no greater element yet to its right.

**Complexity:** O(n+m) time, O(n) extra space.

**Mistake to catch:** Comparing with every later element; forgetting unresolved → -1.

**Complete solution:**

```python
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater, stack = {}, []
        for x in nums2:
            while stack and stack[-1] < x:
                next_greater[stack.pop()] = x
            stack.append(x)
        return [next_greater.get(x, -1) for x in nums1]
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `next_greater, stack = {}, []` — Update unresolved items, maintaining the stated stack invariant.
- 4: `for x in nums2:` — Process the next element or candidate. State what remains invariant after each iteration.
- 5: `while stack and stack[-1] < x:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 6: `next_greater[stack.pop()] = x` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 7: `stack.append(x)` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 8: `return [next_greater.get(x, -1) for x in nums1]` — Finish with the value or status required by the question. Compare its type to the contract.


### H2 · LC 739 — Daily Temperatures

**LeetCode:** https://leetcode.com/problems/daily-temperatures/
**Difficulty:** Medium | **Syllabus:** Mandatory · Medium–advanced

**Question, plain English:** For each day, return the number of days until a strictly warmer temperature, or 0.

**Sample:** [73,74,75,71,69,72,76,73] → [1,1,4,2,1,1,0,0]

**Recognize:** Waiting distance → monotonic stack of indices

**Trace:** At day 5 temperature 72, pop day 4 (69) → 1 and day 3 (71) → 2.

**Algorithm plan:** Maintain unresolved indices whose temperatures decrease; new warm day resolves smaller tops.

**Edge cases:** Repeated equal temperatures; strictly warmer; never warmer.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** How do we compute distance between days? / Push indices, not temperatures. / When temperature[i] > temperature[top], set answer[top]=i-top.

**PRIVATE instructor derivation:** Maintain unresolved indices whose temperatures decrease; new warm day resolves smaller tops.

**Correctness invariant:** Stack contains unresolved days; temperatures at indices are nonincreasing.

**Complexity:** O(n) time, O(n) space.

**Mistake to catch:** Storing only temperatures rather than indices needed for distance.

**Complete solution:**

```python
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                j = stack.pop()
                ans[j] = i - j
            stack.append(i)
        return ans
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def dailyTemperatures(self, temperatures: List[int]) -> List[int]:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `ans = [0] * len(temperatures)` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 5: `for i, t in enumerate(temperatures):` — Process the next element or candidate. State what remains invariant after each iteration.
- 6: `while stack and temperatures[stack[-1]] < t:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 7: `j = stack.pop()` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 8: `ans[j] = i - j` — Compute or update the algorithm state; trace the new value on the displayed example.
- 9: `stack.append(i)` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 10: `return ans` — Finish with the value or status required by the question. Compare its type to the contract.


### H3 · LC 622 — Design Circular Queue

**LeetCode:** https://leetcode.com/problems/design-circular-queue/
**Difficulty:** Medium | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Implement enQueue, deQueue, Front, Rear, isEmpty and isFull for fixed capacity k.

**Sample:** k=3: enQueue(1), enQueue(2), enQueue(3) → True; enQueue(4) → False; Rear() → 3

**Recognize:** Fixed-capacity FIFO + wraparound → circular array

**Trace:** k=3 full [1,2,3]; deQueue advances head; enQueue(4) wraps into freed slot.

**Algorithm plan:** Keep buffer[k], head and size; write at (head+size)%k; remove by advancing head.

**Edge cases:** Full/empty; one slot; modulo wraparound.

**Blank reconstructed Python 3 starter:**

```python
class MyCircularQueue:
    def __init__(self, k: int):
        # TODO: implement the algorithm
        pass
    def enQueue(self, value: int) -> bool:
        # TODO: implement the algorithm
        pass
    def deQueue(self) -> bool:
        # TODO: implement the algorithm
        pass
    def Front(self) -> int:
        # TODO: implement the algorithm
        pass
    def Rear(self) -> int:
        # TODO: implement the algorithm
        pass
    def isEmpty(self) -> bool:
        # TODO: implement the algorithm
        pass
    def isFull(self) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What two facts do you need to track? / Use head index plus size (0..k). / rear index=(head+size-1)%k when nonempty.

**PRIVATE instructor derivation:** Keep buffer[k], head and size; write at (head+size)%k; remove by advancing head.

**Correctness invariant:** Buffer positions from head for size slots (circularly) contain the queue.

**Complexity:** O(1) operation time; O(k) space.

**Mistake to catch:** Confusing full with empty or forgetting modulo at rear.

**Complete solution:**

```python
class MyCircularQueue:
    def __init__(self, k: int):
        self.data = [0] * k
        self.head = 0
        self.size = 0
        self.k = k
    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False
        self.data[(self.head + self.size) % self.k] = value
        self.size += 1
        return True
    def deQueue(self) -> bool:
        if self.isEmpty(): return False
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True
    def Front(self) -> int:
        return -1 if self.isEmpty() else self.data[self.head]
    def Rear(self) -> int:
        return -1 if self.isEmpty() else self.data[(self.head+self.size-1)%self.k]
    def isEmpty(self) -> bool:
        return self.size == 0
    def isFull(self) -> bool:
        return self.size == self.k
```

**Explain lines:**
- 1: `class MyCircularQueue:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def __init__(self, k: int):` — Initialize persistent data structure state before any operation is called.
- 3: `self.data = [0] * k` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `self.head = 0` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 5: `self.size = 0` — Track live elements separately to distinguish full and empty.
- 6: `self.k = k` — Compute or update the algorithm state; trace the new value on the displayed example.
- 7: `def enQueue(self, value: int) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 8: `if self.isFull(): return False` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 9: `self.data[(self.head + self.size) % self.k] = value` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 10: `self.size += 1` — Track live elements separately to distinguish full and empty.
- 11: `return True` — Finish with the value or status required by the question. Compare its type to the contract.
- 12: `def deQueue(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 13: `if self.isEmpty(): return False` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 14: `self.head = (self.head + 1) % self.k` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 15: `self.size -= 1` — Track live elements separately to distinguish full and empty.
- 16: `return True` — Finish with the value or status required by the question. Compare its type to the contract.
- 17: `def Front(self) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 18: `return -1 if self.isEmpty() else self.data[self.head]` — Finish with the value or status required by the question. Compare its type to the contract.
- 19: `def Rear(self) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 20: `return -1 if self.isEmpty() else self.data[(self.head+self.size-1)%self.k]` — Finish with the value or status required by the question. Compare its type to the contract.
- 21: `def isEmpty(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 22: `return self.size == 0` — Finish with the value or status required by the question. Compare its type to the contract.
- 23: `def isFull(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 24: `return self.size == self.k` — Finish with the value or status required by the question. Compare its type to the contract.


### H3 · LC 1700 — Number of Students Unable to Eat Lunch

**LeetCode:** https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/
**Difficulty:** Easy | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Students in a queue prefer sandwich type 0 or 1; sandwiches served from stack top. Count students unable to eat after rotation can no longer help.

**Sample:** students=[1,1,0,0], sandwiches=[0,1,0,1] → 0

**Recognize:** Only available preference counts matter for stopping

**Trace:** First sandwich 0: a 0 student eventually rotates forward, consume; remaining counts progress.

**Algorithm plan:** Count preferences; for each sandwich, if nobody wants it stop; otherwise consume one count.

**Edge cases:** All students want opposite type; none left.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What prevents any student from eating? / Count 0 and 1 preferences. / If count[top sandwich]==0, remaining students cannot progress.

**PRIVATE instructor derivation:** Count preferences; for each sandwich, if nobody wants it stop; otherwise consume one count.

**Correctness invariant:** The count of each preference is unchanged by queue rotation.

**Complexity:** O(n) time, O(1) extra space.

**Mistake to catch:** Simulating endless rotations when nobody wants current sandwich.

**Complete solution:**

```python
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        counts = [students.count(0), students.count(1)]
        for s in sandwiches:
            if counts[s] == 0: break
            counts[s] -= 1
        return sum(counts)
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def countStudents(self, students: List[int], sandwiches: List[int]) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `counts = [students.count(0), students.count(1)]` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `for s in sandwiches:` — Process the next element or candidate. State what remains invariant after each iteration.
- 5: `if counts[s] == 0: break` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 6: `counts[s] -= 1` — Compute or update the algorithm state; trace the new value on the displayed example.
- 7: `return sum(counts)` — Finish with the value or status required by the question. Compare its type to the contract.


### H4 · LC 35 — Search Insert Position

**LeetCode:** https://leetcode.com/problems/search-insert-position/
**Difficulty:** Easy | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Sorted unique array: return target index if found, otherwise the index where it should be inserted in sorted order.

**Sample:** nums=[1,3,5,6], target=2 → 1

**Recognize:** First element ≥ target / lower bound

**Trace:** [1,3,5,6], t=2: mid=2 (5) => hi=2; mid=1 (3)=>hi=1; mid=0 (1)=>lo=1.

**Algorithm plan:** Binary search half-open [lo,hi), keeping answer at lo after loop.

**Edge cases:** Target smaller than all; greater than all; empty.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Which position could accept target? / Find first index with nums[i] ≥ target. / Use hi=len(nums) and while lo<hi.

**PRIVATE instructor derivation:** Binary search half-open [lo,hi), keeping answer at lo after loop.

**Correctness invariant:** All indices below lo are <target; all at/above hi are ≥target.

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Returning -1 when target is absent instead of insertion point.

**Complete solution:**

```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target: lo = mid + 1
            else: hi = mid
        return lo
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def searchInsert(self, nums: List[int], target: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(nums)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo + hi) // 2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if nums[mid] < target: lo = mid + 1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `else: hi = mid` — Handle the complementary case that did not satisfy the earlier condition.
- 8: `return lo` — Finish with the value or status required by the question. Compare its type to the contract.


### H4 · LC 34 — Find First and Last Position of Element in Sorted Array

**LeetCode:** https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
**Difficulty:** Medium | **Syllabus:** Mandatory · Medium–advanced

**Question, plain English:** Sorted array may repeat target. Return [first_index,last_index], or [-1,-1] if absent.

**Sample:** [5,7,7,8,8,10], target=8 → [3,4]

**Recognize:** Duplicate span → two binary boundary searches

**Trace:** For target 8: lower bound index 3; upper bound index 5; answer [3,4].

**Algorithm plan:** Find first ≥target, then first >target; second index minus one is last.

**Edge cases:** Absent target; all equal; empty array.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What are the two boundaries? / Implement first ≥ x and first > x. / If lower-bound index is out of range or unequal, [-1,-1].

**PRIVATE instructor derivation:** Find first ≥target, then first >target; second index minus one is last.

**Correctness invariant:** Each boundary binary search maintains a monotonic split.

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Stopping at any match rather than finding both ends.

**Complete solution:**

```python
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def bound(strict):
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] < target or (strict and nums[mid] == target):
                    lo = mid + 1
                else: hi = mid
            return lo
        first = bound(False)
        if first == len(nums) or nums[first] != target: return [-1, -1]
        return [first, bound(True) - 1]
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def searchRange(self, nums: List[int], target: int) -> List[int]:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `def bound(strict):` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 4: `lo, hi = 0, len(nums)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 5: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 6: `mid = (lo + hi) // 2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 7: `if nums[mid] < target or (strict and nums[mid] == target):` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `lo = mid + 1` — Move the interval boundary; verify the true answer remains inside the new interval.
- 9: `else: hi = mid` — Handle the complementary case that did not satisfy the earlier condition.
- 10: `return lo` — Finish with the value or status required by the question. Compare its type to the contract.
- 11: `first = bound(False)` — Compute or update the algorithm state; trace the new value on the displayed example.
- 12: `if first == len(nums) or nums[first] != target: return [-1, -1]` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 13: `return [first, bound(True) - 1]` — Finish with the value or status required by the question. Compare its type to the contract.


### H5 · LC 1539 — Kth Missing Positive Number

**LeetCode:** https://leetcode.com/problems/kth-missing-positive-number/
**Difficulty:** Easy | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Given strictly increasing positive arr, return the kth missing positive integer.

**Sample:** arr=[2,3,4,7,11], k=5 → 9

**Recognize:** Missing count at index i is arr[i]-i-1

**Trace:** Missing counts 1,1,1,3,6; first ≥5 at index 4; 4+5=9.

**Algorithm plan:** Binary search first index where missing_count >= k; answer lo+k.

**Edge cases:** Missing before first; k beyond last; empty list.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** How many positives should exist through arr[i]? / Expected count i+1; missing=arr[i]-(i+1). / Find first missing count ≥ k; answer k+lo.

**PRIVATE instructor derivation:** Binary search first index where missing_count >= k; answer lo+k.

**Correctness invariant:** Before lo fewer than k numbers are missing; from hi onwards ≥k.

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Using array index i instead of missing_count difference.

**Complete solution:**

```python
class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo+hi)//2
            if arr[mid]-mid-1 < k: lo = mid+1
            else: hi = mid
        return lo+k
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def findKthPositive(self, arr: List[int], k: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(arr)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if arr[mid]-mid-1 < k: lo = mid+1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `else: hi = mid` — Handle the complementary case that did not satisfy the earlier condition.
- 8: `return lo+k` — Finish with the value or status required by the question. Compare its type to the contract.


### H5 · LC 81 — Search in Rotated Sorted Array II

**LeetCode:** https://leetcode.com/problems/search-in-rotated-sorted-array-ii/
**Difficulty:** Medium | **Syllabus:** Mandatory · Medium–advanced

**Question, plain English:** Rotated sorted array may contain duplicates. Return whether target exists.

**Sample:** nums=[2,5,6,0,0,1,2], target=0 → True

**Recognize:** Rotated search + duplicate ambiguity

**Trace:** [2,5,6,0,0,1,2]: mid=0 → True for target 0; duplicates can force trimming in other cases.

**Algorithm plan:** Compare mid. If nums[lo]==nums[mid]==nums[hi], trim ends; otherwise choose sorted half.

**Edge cases:** [1,0,1,1,1] target 0; all equal; empty.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Can you always tell which half is sorted? / When lo,mid,hi all equal, shrink both ends. / Otherwise use range comparisons on known sorted half.

**PRIVATE instructor derivation:** Compare mid. If nums[lo]==nums[mid]==nums[hi], trim ends; otherwise choose sorted half.

**Correctness invariant:** If target exists, at least one remaining candidate index could hold it.

**Complexity:** Average O(log n), worst O(n) time; O(1) space.

**Mistake to catch:** Assuming a strict sorted half when endpoints equal.

**Complete solution:**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            mid = (lo+hi)//2
            if nums[mid] == target: return True
            if nums[lo] == nums[mid] == nums[hi]:
                lo += 1
                hi -= 1
            elif nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]: hi = mid-1
                else: lo = mid+1
            else:
                if nums[mid] < target <= nums[hi]: lo = mid+1
                else: hi = mid-1
        return False
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def search(self, nums: List[int], target: int) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(nums)-1` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo <= hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if nums[mid] == target: return True` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `if nums[lo] == nums[mid] == nums[hi]:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `lo += 1` — Compute or update the algorithm state; trace the new value on the displayed example.
- 9: `hi -= 1` — Compute or update the algorithm state; trace the new value on the displayed example.
- 10: `elif nums[lo] <= nums[mid]:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 11: `if nums[lo] <= target < nums[mid]: hi = mid-1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 12: `else: lo = mid+1` — Handle the complementary case that did not satisfy the earlier condition.
- 13: `else:` — Handle the complementary case that did not satisfy the earlier condition.
- 14: `if nums[mid] < target <= nums[hi]: lo = mid+1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 15: `else: hi = mid-1` — Handle the complementary case that did not satisfy the earlier condition.
- 16: `return False` — Finish with the value or status required by the question. Compare its type to the contract.


### H6 · LC 875 — Koko Eating Bananas

**LeetCode:** https://leetcode.com/problems/koko-eating-bananas/
**Difficulty:** Medium | **Syllabus:** Mandatory · Competitive

**Question, plain English:** Koko eats at speed k bananas/hour, but only one pile per hour; find smallest k finishing all piles within h hours.

**Sample:** piles=[3,6,7,11], h=8 → 4

**Recognize:** Minimum feasible speed → binary search on answer

**Trace:** At speed4: hours 1+2+2+3=8; speed3 needs >8.

**Algorithm plan:** Feasibility: sum((pile+k-1)//k) ≤ h; search k from 1 to max(piles).

**Edge cases:** One huge pile; h equal to pile count; ceil rounding.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** If k increases, do hours increase or decrease? / Build hours(k) with ceiling division. / Binary search smallest k with hours(k)≤h.

**PRIVATE instructor derivation:** Feasibility: sum((pile+k-1)//k) ≤ h; search k from 1 to max(piles).

**Correctness invariant:** All speeds below lo are infeasible; hi remains feasible.

**Complexity:** O(n log max(piles)) time, O(1) space.

**Mistake to catch:** Using floor division to calculate hours; choosing speed 0.

**Complete solution:**

```python
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        while lo < hi:
            mid = (lo+hi)//2
            hours = sum((p+mid-1)//mid for p in piles)
            if hours <= h: hi = mid
            else: lo = mid+1
        return lo
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def minEatingSpeed(self, piles: List[int], h: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 1, max(piles)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `hours = sum((p+mid-1)//mid for p in piles)` — Compute feasibility for one candidate answer before adjusting the binary search.
- 7: `if hours <= h: hi = mid` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `else: lo = mid+1` — Handle the complementary case that did not satisfy the earlier condition.
- 9: `return lo` — Finish with the value or status required by the question. Compare its type to the contract.


### H6 · LC 1011 — Capacity To Ship Packages Within D Days

**LeetCode:** https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
**Difficulty:** Medium | **Syllabus:** Mandatory · Medium–advanced

**Question, plain English:** Ship weights in their original order, contiguous by day. Find minimum daily capacity to finish within days.

**Sample:** weights=[1,2,3,4,5,6,7,8,9,10], days=5 → 15

**Recognize:** Min feasible capacity / ordered packing simulation

**Trace:** Capacity15: days [1,2,3,4,5], [6,7], [8], [9], [10] → 5.

**Algorithm plan:** Search between max(weights) and sum(weights); simulate required days by starting new day before exceeding capacity.

**Edge cases:** Single package heavier than proposed capacity; one day; many days.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Does bigger capacity ever require more days? / Simulate days used at a fixed capacity, preserving order. / Binary search smallest capacity with used_days≤days.

**PRIVATE instructor derivation:** Search between max(weights) and sum(weights); simulate required days by starting new day before exceeding capacity.

**Correctness invariant:** All capacities below lo are infeasible; hi feasible.

**Complexity:** O(n log sum(weights)) time, O(1) space.

**Mistake to catch:** Reordering weights or forgetting reset when starting a new day.

**Complete solution:**

```python
class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def feasible(cap):
            used, load = 1, 0
            for w in weights:
                if load + w > cap:
                    used += 1
                    load = 0
                load += w
            return used <= days
        lo, hi = max(weights), sum(weights)
        while lo < hi:
            mid = (lo+hi)//2
            if feasible(mid): hi = mid
            else: lo = mid+1
        return lo
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def shipWithinDays(self, weights: List[int], days: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `def feasible(cap):` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 4: `used, load = 1, 0` — Compute feasibility for one candidate answer before adjusting the binary search.
- 5: `for w in weights:` — Process the next element or candidate. State what remains invariant after each iteration.
- 6: `if load + w > cap:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `used += 1` — Compute feasibility for one candidate answer before adjusting the binary search.
- 8: `load = 0` — Compute or update the algorithm state; trace the new value on the displayed example.
- 9: `load += w` — Compute or update the algorithm state; trace the new value on the displayed example.
- 10: `return used <= days` — Finish with the value or status required by the question. Compare its type to the contract.
- 11: `lo, hi = max(weights), sum(weights)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 12: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 13: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 14: `if feasible(mid): hi = mid` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 15: `else: lo = mid+1` — Handle the complementary case that did not satisfy the earlier condition.
- 16: `return lo` — Finish with the value or status required by the question. Compare its type to the contract.


## Remaining Competitive + Medium–Advanced LeetCode

### H1 · LC 682 — Baseball Game

**LeetCode:** https://leetcode.com/problems/baseball-game/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Interpret scores: integer records new score; C removes last; D doubles last; + sums last two. Return total.

**Sample:** ["5","2","C","D","+"] → 30

**Recognize:** Undo recent result / prior two scores → stack

**Trace:** 5→[5],2→[5,2],C→[5],D→[5,10],+→[5,10,15].

**Algorithm plan:** Keep valid round scores only and implement each operation against the end.

**Edge cases:** Negative scores; remove after several scores.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Which historical values remain valid? / C is pop; D uses top; + uses last two. / Sum the stack at the end.

**PRIVATE instructor derivation:** Keep valid round scores only and implement each operation against the end.

**Correctness invariant:** The stack stores only valid recorded scores.

**Complexity:** O(n) time, O(n) space.

**Mistake to catch:** Treating C as zero score instead of removing the round.

**Complete solution:**

```python
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for op in operations:
            if op == 'C': scores.pop()
            elif op == 'D': scores.append(2 * scores[-1])
            elif op == '+': scores.append(scores[-1] + scores[-2])
            else: scores.append(int(op))
        return sum(scores)
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def calPoints(self, operations: List[str]) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `scores = []` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `for op in operations:` — Process the next element or candidate. State what remains invariant after each iteration.
- 5: `if op == 'C': scores.pop()` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 6: `elif op == 'D': scores.append(2 * scores[-1])` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `elif op == '+': scores.append(scores[-1] + scores[-2])` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `else: scores.append(int(op))` — Handle the complementary case that did not satisfy the earlier condition.
- 9: `return sum(scores)` — Finish with the value or status required by the question. Compare its type to the contract.


### H2 · LC 155 — Min Stack

**LeetCode:** https://leetcode.com/problems/min-stack/
**Difficulty:** Medium | **Syllabus:** Competitive

**Question, plain English:** Support push, pop, top and getMin; each operation should take O(1) time.

**Sample:** push(-2), push(0), push(-3), getMin() → -3; pop(), getMin() → -2

**Recognize:** Minimum so far alongside every push → paired stack

**Trace:** push -2 stores (-2,-2); 0 stores (0,-2); -3 stores (-3,-3).

**Algorithm plan:** Store (value, min_so_far) per element, or use a parallel min stack.

**Edge cases:** Duplicate minima; pop back to previous minimum.

**Blank reconstructed Python 3 starter:**

```python
class MinStack:
    def __init__(self):
        # TODO: implement the algorithm
        pass
    def push(self, val: int) -> None:
        # TODO: implement the algorithm
        pass
    def pop(self) -> None:
        # TODO: implement the algorithm
        pass
    def top(self) -> int:
        # TODO: implement the algorithm
        pass
    def getMin(self) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** How could min be remembered as history changes? / Save current minimum with every entry. / On pop, previous minimum is automatically restored.

**PRIVATE instructor derivation:** Store (value, min_so_far) per element, or use a parallel min stack.

**Correctness invariant:** Each pair records min of all values through that stack entry.

**Complexity:** O(1) per operation, O(n) space.

**Mistake to catch:** Recomputing min over all elements on every getMin call.

**Complete solution:**

```python
class MinStack:
    def __init__(self):
        self.stack = []
    def push(self, val: int) -> None:
        minimum = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, minimum))
    def pop(self) -> None:
        self.stack.pop()
    def top(self) -> int:
        return self.stack[-1][0]
    def getMin(self) -> int:
        return self.stack[-1][1]
```

**Explain lines:**
- 1: `class MinStack:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def __init__(self):` — Initialize persistent data structure state before any operation is called.
- 3: `self.stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 4: `def push(self, val: int) -> None:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 5: `minimum = min(val, self.stack[-1][1]) if self.stack else val` — Update unresolved items, maintaining the stated stack invariant.
- 6: `self.stack.append((val, minimum))` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 7: `def pop(self) -> None:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 8: `self.stack.pop()` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 9: `def top(self) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 10: `return self.stack[-1][0]` — Finish with the value or status required by the question. Compare its type to the contract.
- 11: `def getMin(self) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 12: `return self.stack[-1][1]` — Finish with the value or status required by the question. Compare its type to the contract.


### H2 · LC 844 — Backspace String Compare

**LeetCode:** https://leetcode.com/problems/backspace-string-compare/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Treat # as backspace in two strings; compare the resulting typed text.

**Sample:** s="ab#c", t="ad#c" → True

**Recognize:** Undo last typed character → stack

**Trace:** ab#c → a then c → ac; ad#c → ac.

**Algorithm plan:** Reduce each string by popping on #; compare results.

**Edge cases:** Backspaces when empty; repeated #.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What does # undo? / Build a typed-character stack for each input. / Compare final stacks.

**PRIVATE instructor derivation:** Reduce each string by popping on #; compare results.

**Correctness invariant:** After each character, stack equals current text.

**Complexity:** O(n+m) time, O(n+m) space.

**Mistake to catch:** Removing # but not the preceding typed character.

**Complete solution:**

```python
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def type_text(text):
            stack = []
            for ch in text:
                if ch == '#':
                    if stack: stack.pop()
                else: stack.append(ch)
            return stack
        return type_text(s) == type_text(t)
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def backspaceCompare(self, s: str, t: str) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `def type_text(text):` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 4: `stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 5: `for ch in text:` — Process the next element or candidate. State what remains invariant after each iteration.
- 6: `if ch == '#':` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `if stack: stack.pop()` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `else: stack.append(ch)` — Handle the complementary case that did not satisfy the earlier condition.
- 9: `return stack` — Finish with the value or status required by the question. Compare its type to the contract.
- 10: `return type_text(s) == type_text(t)` — Finish with the value or status required by the question. Compare its type to the contract.


### H2 · LC 901 — Online Stock Span

**LeetCode:** https://leetcode.com/problems/online-stock-span/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** On next(price), return consecutive recent days (including today) whose price is ≤ today’s price.

**Sample:** prices 100,80,60,70,60,75,85 → spans 1,1,1,2,1,4,6

**Recognize:** Previous greater blocker → monotonic stack with counts

**Trace:** At 75, pop 60 (1) and 70 (2), total span 4 including today.

**Algorithm plan:** Pop previous prices ≤ current, accumulating their spans; push (price, span).

**Edge cases:** Equal prices count; long increasing run.

**Blank reconstructed Python 3 starter:**

```python
class StockSpanner:
    def __init__(self):
        # TODO: implement the algorithm
        pass
    def next(self, price: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What makes a prior day part of today’s span? / Each stack pair stores price and already-compressed span. / Pop while previous price ≤ current and add its span.

**PRIVATE instructor derivation:** Pop previous prices ≤ current, accumulating their spans; push (price, span).

**Correctness invariant:** Stack prices strictly decrease; spans summarize absorbed days.

**Complexity:** Amortized O(1) per next, O(n) space.

**Mistake to catch:** Using < instead of ≤ and missing equal-price days.

**Complete solution:**

```python
class StockSpanner:
    def __init__(self):
        self.stack = []
    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
```

**Explain lines:**
- 1: `class StockSpanner:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def __init__(self):` — Initialize persistent data structure state before any operation is called.
- 3: `self.stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 4: `def next(self, price: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 5: `span = 1` — Compute or update the algorithm state; trace the new value on the displayed example.
- 6: `while self.stack and self.stack[-1][0] <= price:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 7: `span += self.stack.pop()[1]` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 8: `self.stack.append((price, span))` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 9: `return span` — Finish with the value or status required by the question. Compare its type to the contract.


### H2 · LC 503 — Next Greater Element II

**LeetCode:** https://leetcode.com/problems/next-greater-element-ii/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** For each circular-array position, return the first strictly greater value when moving right with wraparound, or -1.

**Sample:** [1,2,1] → [2,-1,2]

**Recognize:** Circular next greater → twice-around monotonic stack

**Trace:** [1,2,1]: day/index 0 resolved at 1; index 2 resolved at wrapped 1.

**Algorithm plan:** Scan 2n indices modulo n, push each index during first pass only; resolve when larger value appears.

**Edge cases:** All equal; largest element; single element.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** How can we simulate wraparound? / Iterate range(2*n) and use i%n. / Only push unresolved indices in the first n positions.

**PRIVATE instructor derivation:** Scan 2n indices modulo n, push each index during first pass only; resolve when larger value appears.

**Correctness invariant:** Stack holds indices whose greater circular successor is not yet found.

**Complexity:** O(n) time, O(n) space.

**Mistake to catch:** Pushing indices again during second pass or treating equal as greater.

**Complete solution:**

```python
class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [-1] * n
        stack = []
        for i in range(2 * n):
            j = i % n
            while stack and nums[stack[-1]] < nums[j]:
                ans[stack.pop()] = nums[j]
            if i < n: stack.append(j)
        return ans
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def nextGreaterElements(self, nums: List[int]) -> List[int]:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `n = len(nums)` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `ans = [-1] * n` — Compute or update the algorithm state; trace the new value on the displayed example.
- 5: `stack = []` — Update unresolved items, maintaining the stated stack invariant.
- 6: `for i in range(2 * n):` — Process the next element or candidate. State what remains invariant after each iteration.
- 7: `j = i % n` — Compute or update the algorithm state; trace the new value on the displayed example.
- 8: `while stack and nums[stack[-1]] < nums[j]:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 9: `ans[stack.pop()] = nums[j]` — Remove the most recent stack value or oldest deque value; confirm removal order and valid nonempty state.
- 10: `if i < n: stack.append(j)` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 11: `return ans` — Finish with the value or status required by the question. Compare its type to the contract.


### H3 · LC 933 — Number of Recent Calls

**LeetCode:** https://leetcode.com/problems/number-of-recent-calls/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** On ping(t), count requests in inclusive interval [t-3000, t], with increasing timestamps.

**Sample:** ping(1), ping(100), ping(3001), ping(3002) → 1,2,3,3

**Recognize:** Expiring old timestamps → deque

**Trace:** At t=3002 the request at t=1 expires; 100,3001,3002 remain.

**Algorithm plan:** Append timestamp, popleft times less than t-3000, return length.

**Edge cases:** Inclusive cutoff; sparse times.

**Blank reconstructed Python 3 starter:**

```python
class RecentCounter:
    def __init__(self):
        # TODO: implement the algorithm
        pass
    def ping(self, t: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What timestamps are too old? / Queue timestamps with deque. / While front < t-3000, popleft.

**PRIVATE instructor derivation:** Append timestamp, popleft times less than t-3000, return length.

**Correctness invariant:** Deque contains exactly calls in the active window.

**Complexity:** Amortized O(1) per ping, O(w) pending-window space.

**Mistake to catch:** Removing time equal to t-3000, which is still valid.

**Complete solution:**

```python
from collections import deque
class RecentCounter:
    def __init__(self):
        self.calls = deque()
    def ping(self, t: int) -> int:
        self.calls.append(t)
        while self.calls[0] < t - 3000:
            self.calls.popleft()
        return len(self.calls)
```

**Explain lines:**
- 1: `from collections import deque` — Execute this statement and predict its effect on the next iteration.
- 2: `class RecentCounter:` — LeetCode will instantiate this class; keep the required class name.
- 3: `def __init__(self):` — Initialize persistent data structure state before any operation is called.
- 4: `self.calls = deque()` — Compute or update the algorithm state; trace the new value on the displayed example.
- 5: `def ping(self, t: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 6: `self.calls.append(t)` — Record a new unresolved candidate or a new value at the end of the list/queue.
- 7: `while self.calls[0] < t - 3000:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 8: `self.calls.popleft()` — Execute this statement and predict its effect on the next iteration.
- 9: `return len(self.calls)` — Finish with the value or status required by the question. Compare its type to the contract.


### H3 · LC 649 — Dota2 Senate

**LeetCode:** https://leetcode.com/problems/dota2-senate/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** R and D senators take turns in cyclic order and ban an opponent; return winning party.

**Sample:** "RD" → "Radiant"; "RDD" → "Dire"

**Recognize:** Cyclic turn order / earliest active senator → queues

**Trace:** RDD: R at 0 bans D at 1; D at 2 bans future R → Dire.

**Algorithm plan:** Queue the indices of each party. Earlier index acts and returns at index+n; loser is removed.

**Edge cases:** All one party; alternating order.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Which senator acts first? / Store active R and D positions in deques. / Earlier turn requeues at current index+n; later turn is banned.

**PRIVATE instructor derivation:** Queue the indices of each party. Earlier index acts and returns at index+n; loser is removed.

**Correctness invariant:** Queue front is the next active senator for that party.

**Complexity:** O(n) time, O(n) space (amortized turns).

**Mistake to catch:** Counting party totals only and ignoring ban order.

**Complete solution:**

```python
from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        r = deque(i for i, ch in enumerate(senate) if ch == 'R')
        d = deque(i for i, ch in enumerate(senate) if ch == 'D')
        while r and d:
            ri, di = r.popleft(), d.popleft()
            if ri < di: r.append(ri + n)
            else: d.append(di + n)
        return 'Radiant' if r else 'Dire' 
```

**Explain lines:**
- 1: `from collections import deque` — Execute this statement and predict its effect on the next iteration.
- 2: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 3: `def predictPartyVictory(self, senate: str) -> str:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 4: `n = len(senate)` — Compute or update the algorithm state; trace the new value on the displayed example.
- 5: `r = deque(i for i, ch in enumerate(senate) if ch == 'R')` — Compute or update the algorithm state; trace the new value on the displayed example.
- 6: `d = deque(i for i, ch in enumerate(senate) if ch == 'D')` — Compute or update the algorithm state; trace the new value on the displayed example.
- 7: `while r and d:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 8: `ri, di = r.popleft(), d.popleft()` — Compute or update the algorithm state; trace the new value on the displayed example.
- 9: `if ri < di: r.append(ri + n)` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 10: `else: d.append(di + n)` — Handle the complementary case that did not satisfy the earlier condition.
- 11: `return 'Radiant' if r else 'Dire'` — Finish with the value or status required by the question. Compare its type to the contract.


### H3 · LC 641 — Design Circular Deque

**LeetCode:** https://leetcode.com/problems/design-circular-deque/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** Fixed-capacity double-ended queue: insert/delete at front and rear; inspect both ends; empty/full queries.

**Sample:** k=3: insertLast(1),insertLast(2),insertFront(3)→True; insertFront(4)→False; getRear()→2

**Recognize:** Both ends + fixed capacity → circular deque

**Trace:** After [1,2], insertFront(3) stores 3 before the old head; logical order [3,1,2].

**Algorithm plan:** Track array, head and size; insertFront decreases head modulo k; insertLast writes at (head+size)%k.

**Edge cases:** Capacity 1; wrap; empty return -1.

**Blank reconstructed Python 3 starter:**

```python
class MyCircularDeque:
    def __init__(self, k: int):
        # TODO: implement the algorithm
        pass
    def insertFront(self, value: int) -> bool:
        # TODO: implement the algorithm
        pass
    def insertLast(self, value: int) -> bool:
        # TODO: implement the algorithm
        pass
    def deleteFront(self) -> bool:
        # TODO: implement the algorithm
        pass
    def deleteLast(self) -> bool:
        # TODO: implement the algorithm
        pass
    def getFront(self) -> int:
        # TODO: implement the algorithm
        pass
    def getRear(self) -> int:
        # TODO: implement the algorithm
        pass
    def isEmpty(self) -> bool:
        # TODO: implement the algorithm
        pass
    def isFull(self) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** How does the first index change on insertFront? / head=(head-1)%k; track size. / Rear value index=(head+size-1)%k.

**PRIVATE instructor derivation:** Track array, head and size; insertFront decreases head modulo k; insertLast writes at (head+size)%k.

**Correctness invariant:** Logical elements occupy size successive positions from head modulo k.

**Complexity:** O(1) per operation, O(k) space.

**Mistake to catch:** Moving all elements on front insertion instead of rotating head.

**Complete solution:**

```python
class MyCircularDeque:
    def __init__(self, k: int):
        self.data = [0] * k
        self.k, self.head, self.size = k, 0, 0
    def insertFront(self, value: int) -> bool:
        if self.isFull(): return False
        self.head = (self.head - 1) % self.k
        self.data[self.head] = value
        self.size += 1
        return True
    def insertLast(self, value: int) -> bool:
        if self.isFull(): return False
        self.data[(self.head + self.size) % self.k] = value
        self.size += 1
        return True
    def deleteFront(self) -> bool:
        if self.isEmpty(): return False
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True
    def deleteLast(self) -> bool:
        if self.isEmpty(): return False
        self.size -= 1
        return True
    def getFront(self) -> int:
        return -1 if self.isEmpty() else self.data[self.head]
    def getRear(self) -> int:
        return -1 if self.isEmpty() else self.data[(self.head+self.size-1)%self.k]
    def isEmpty(self) -> bool:
        return self.size == 0
    def isFull(self) -> bool:
        return self.size == self.k
```

**Explain lines:**
- 1: `class MyCircularDeque:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def __init__(self, k: int):` — Initialize persistent data structure state before any operation is called.
- 3: `self.data = [0] * k` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `self.k, self.head, self.size = k, 0, 0` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 5: `def insertFront(self, value: int) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 6: `if self.isFull(): return False` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `self.head = (self.head - 1) % self.k` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 8: `self.data[self.head] = value` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 9: `self.size += 1` — Track live elements separately to distinguish full and empty.
- 10: `return True` — Finish with the value or status required by the question. Compare its type to the contract.
- 11: `def insertLast(self, value: int) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 12: `if self.isFull(): return False` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 13: `self.data[(self.head + self.size) % self.k] = value` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 14: `self.size += 1` — Track live elements separately to distinguish full and empty.
- 15: `return True` — Finish with the value or status required by the question. Compare its type to the contract.
- 16: `def deleteFront(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 17: `if self.isEmpty(): return False` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 18: `self.head = (self.head + 1) % self.k` — Update or read the circular-buffer front position; wrapping uses modulo capacity.
- 19: `self.size -= 1` — Track live elements separately to distinguish full and empty.
- 20: `return True` — Finish with the value or status required by the question. Compare its type to the contract.
- 21: `def deleteLast(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 22: `if self.isEmpty(): return False` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 23: `self.size -= 1` — Track live elements separately to distinguish full and empty.
- 24: `return True` — Finish with the value or status required by the question. Compare its type to the contract.
- 25: `def getFront(self) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 26: `return -1 if self.isEmpty() else self.data[self.head]` — Finish with the value or status required by the question. Compare its type to the contract.
- 27: `def getRear(self) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 28: `return -1 if self.isEmpty() else self.data[(self.head+self.size-1)%self.k]` — Finish with the value or status required by the question. Compare its type to the contract.
- 29: `def isEmpty(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 30: `return self.size == 0` — Finish with the value or status required by the question. Compare its type to the contract.
- 31: `def isFull(self) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 32: `return self.size == self.k` — Finish with the value or status required by the question. Compare its type to the contract.


### H4 · LC 704 — Binary Search

**LeetCode:** https://leetcode.com/problems/binary-search/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Find target in sorted ascending unique nums, returning its index or -1.

**Sample:** nums=[-1,0,3,5,9,12], target=9 → 4

**Recognize:** Sorted data → binary elimination

**Trace:** mid 2 → 3 too low; search indices 3..5; mid 4 → 9 found.

**Algorithm plan:** Maintain inclusive low/high; compare nums[mid] to target; discard impossible half.

**Edge cases:** Empty; one element; absent.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What condition permits discarding half? / Check sorted property; compute mid. / Move lo=mid+1 or hi=mid-1.

**PRIVATE instructor derivation:** Maintain inclusive low/high; compare nums[mid] to target; discard impossible half.

**Correctness invariant:** If target exists, it stays inside [lo,hi].

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Failing to use mid+1 or mid-1, causing nontermination.

**Complete solution:**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            mid = (lo + hi)//2
            if nums[mid] == target: return mid
            if nums[mid] < target: lo = mid + 1
            else: hi = mid - 1
        return -1
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def search(self, nums: List[int], target: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(nums)-1` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo <= hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo + hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if nums[mid] == target: return mid` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `if nums[mid] < target: lo = mid + 1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `else: hi = mid - 1` — Handle the complementary case that did not satisfy the earlier condition.
- 9: `return -1` — Finish with the value or status required by the question. Compare its type to the contract.


### H4 · LC 367 — Valid Perfect Square

**LeetCode:** https://leetcode.com/problems/valid-perfect-square/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Return whether a positive integer is the square of an integer, without using a built-in sqrt.

**Sample:** num=16 → True; num=14 → False

**Recognize:** Monotonic squares → binary search

**Trace:** 16: 8² too high, 4²=16.

**Algorithm plan:** Search mid in [1,num]; compare mid*mid to num.

**Edge cases:** 1; large values; not a square.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Do squares grow with mid? / Search candidate integer roots. / Compare mid*mid safely with num.

**PRIVATE instructor derivation:** Search mid in [1,num]; compare mid*mid to num.

**Correctness invariant:** Any valid integer root remains in the candidate interval.

**Complexity:** O(log num) time, O(1) space.

**Mistake to catch:** Rounding sqrt and treating approximate floating equality as exact.

**Complete solution:**

```python
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        lo, hi = 1, num
        while lo <= hi:
            mid = (lo+hi)//2
            sq = mid*mid
            if sq == num: return True
            if sq < num: lo = mid+1
            else: hi = mid-1
        return False
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def isPerfectSquare(self, num: int) -> bool:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 1, num` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo <= hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `sq = mid*mid` — Compute or update the algorithm state; trace the new value on the displayed example.
- 7: `if sq == num: return True` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `if sq < num: lo = mid+1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 9: `else: hi = mid-1` — Handle the complementary case that did not satisfy the earlier condition.
- 10: `return False` — Finish with the value or status required by the question. Compare its type to the contract.


### H5 · LC 278 — First Bad Version

**LeetCode:** https://leetcode.com/problems/first-bad-version/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Given monotonic API isBadVersion(v), return first bad version in 1..n.

**Sample:** n=5; versions 4,5 bad → 4

**Recognize:** First True / monotonic predicate

**Trace:** n=5: mid=3 good → lo=4; mid=4 bad → hi=4.

**Algorithm plan:** Binary search lo=1,hi=n; if bad(mid), keep mid as candidate; else discard through mid.

**Edge cases:** First version bad; last version bad.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Does good→bad happen once? / Keep the first bad candidate in interval. / On bad(mid), move hi=mid, not mid-1.

**PRIVATE instructor derivation:** Binary search lo=1,hi=n; if bad(mid), keep mid as candidate; else discard through mid.

**Correctness invariant:** First bad remains in [lo,hi].

**Complexity:** O(log n) API calls, O(1) space.

**Mistake to catch:** Using mid+1 after bad and skipping first bad.

**Complete solution:**

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = (lo+hi)//2
            if isBadVersion(mid): hi = mid
            else: lo = mid+1
        return lo
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def firstBadVersion(self, n: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 1, n` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if isBadVersion(mid): hi = mid` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `else: lo = mid+1` — Handle the complementary case that did not satisfy the earlier condition.
- 8: `return lo` — Finish with the value or status required by the question. Compare its type to the contract.


### H5 · LC 744 — Find Smallest Letter Greater Than Target

**LeetCode:** https://leetcode.com/problems/find-smallest-letter-greater-than-target/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Sorted letters can repeat; return smallest letter strictly greater than target, wrapping to first letter if none.

**Sample:** letters=["c","f","j"], target="j" → "c"

**Recognize:** Upper bound with cyclic wrap

**Trace:** target d → f; target j → wrap to c.

**Algorithm plan:** Find first position letters[i]>target; answer letters[lo % n].

**Edge cases:** Repeated letters; target at largest letter.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Does equal letter qualify? / Binary search first strictly greater letter. / Use modulo length to wrap.

**PRIVATE instructor derivation:** Find first position letters[i]>target; answer letters[lo % n].

**Correctness invariant:** Letters before lo are ≤target.

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Using ≥ rather than > or forgetting wrap.

**Complete solution:**

```python
class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        lo, hi = 0, len(letters)
        while lo < hi:
            mid = (lo+hi)//2
            if letters[mid] <= target: lo = mid+1
            else: hi = mid
        return letters[lo % len(letters)]
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def nextGreatestLetter(self, letters: List[str], target: str) -> str:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(letters)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if letters[mid] <= target: lo = mid+1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `else: hi = mid` — Handle the complementary case that did not satisfy the earlier condition.
- 8: `return letters[lo % len(letters)]` — Finish with the value or status required by the question. Compare its type to the contract.


### H5 · LC 33 — Search in Rotated Sorted Array

**LeetCode:** https://leetcode.com/problems/search-in-rotated-sorted-array/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** Sorted unique array was rotated. Return index of target or -1.

**Sample:** nums=[4,5,6,7,0,1,2], target=0 → 4

**Recognize:** One half remains sorted under unique elements

**Trace:** mid 3 value7; left [4..7] sorted, target 0 outside; search right.

**Algorithm plan:** At mid check target; decide which half is ordered and whether target lies in it.

**Edge cases:** Rotation at zero; missing target; single element.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Which half is ordered? / If nums[lo]≤nums[mid], left is sorted; else right. / Check target’s range before discarding a half.

**PRIVATE instructor derivation:** At mid check target; decide which half is ordered and whether target lies in it.

**Correctness invariant:** Candidate target remains within updated bounds.

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Applying ordinary sorted-array search across the pivot.

**Complete solution:**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            mid = (lo+hi)//2
            if nums[mid] == target: return mid
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]: hi = mid-1
                else: lo = mid+1
            else:
                if nums[mid] < target <= nums[hi]: lo = mid+1
                else: hi = mid-1
        return -1
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def search(self, nums: List[int], target: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(nums)-1` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo <= hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if nums[mid] == target: return mid` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `if nums[lo] <= nums[mid]:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `if nums[lo] <= target < nums[mid]: hi = mid-1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 9: `else: lo = mid+1` — Handle the complementary case that did not satisfy the earlier condition.
- 10: `else:` — Handle the complementary case that did not satisfy the earlier condition.
- 11: `if nums[mid] < target <= nums[hi]: lo = mid+1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 12: `else: hi = mid-1` — Handle the complementary case that did not satisfy the earlier condition.
- 13: `return -1` — Finish with the value or status required by the question. Compare its type to the contract.


### H5 · LC 540 — Single Element in a Sorted Array

**LeetCode:** https://leetcode.com/problems/single-element-in-a-sorted-array/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** Every sorted value appears twice except one; return that single value in logarithmic time.

**Sample:** [1,1,2,3,3,4,4] → 2

**Recognize:** Pairs begin at even indices before singleton

**Trace:** mid=2 value2 vs 3 not equal, so singleton at/before index2.

**Algorithm plan:** Ensure mid is even, compare nums[mid] with nums[mid+1]; matching pair means singleton right.

**Edge cases:** Singleton first or last; one item.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** What shifts after the single item? / Round mid down to even index. / If nums[mid]==nums[mid+1], singleton is later.

**PRIVATE instructor derivation:** Ensure mid is even, compare nums[mid] with nums[mid+1]; matching pair means singleton right.

**Correctness invariant:** Before singleton, duplicates occupy even-odd index pairs.

**Complexity:** O(log n) time, O(1) space.

**Mistake to catch:** Choosing odd mid and comparing the wrong pair alignment.

**Complete solution:**

```python
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums)-1
        while lo < hi:
            mid = (lo+hi)//2
            if mid % 2: mid -= 1
            if nums[mid] == nums[mid+1]: lo = mid+2
            else: hi = mid
        return nums[lo]
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def singleNonDuplicate(self, nums: List[int]) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi = 0, len(nums)-1` — Move the interval boundary; verify the true answer remains inside the new interval.
- 4: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if mid % 2: mid -= 1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `if nums[mid] == nums[mid+1]: lo = mid+2` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `else: hi = mid` — Handle the complementary case that did not satisfy the earlier condition.
- 9: `return nums[lo]` — Finish with the value or status required by the question. Compare its type to the contract.


### H6 · LC 69 — Sqrt(x)

**LeetCode:** https://leetcode.com/problems/sqrtx/
**Difficulty:** Easy | **Syllabus:** Competitive

**Question, plain English:** Return floor of square root of nonnegative integer x without built-in exponent or sqrt.

**Sample:** x=8 → 2

**Recognize:** Greatest integer with square ≤ x

**Trace:** 8: mid4 square16 too high; mid1 good; mid2 good; mid3 too high → 2.

**Algorithm plan:** Binary search candidates from 0 to x and store feasible best.

**Edge cases:** 0,1; very large integers.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** Which roots satisfy r²≤x? / Track last feasible mid. / Move right after feasible square; left after infeasible.

**PRIVATE instructor derivation:** Binary search candidates from 0 to x and store feasible best.

**Correctness invariant:** best is always a tested feasible root.

**Complexity:** O(log(x+1)) time, O(1) space.

**Mistake to catch:** Returning ceil root instead of floor.

**Complete solution:**

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        lo, hi, best = 0, x, 0
        while lo <= hi:
            mid = (lo+hi)//2
            if mid*mid <= x:
                best = mid
                lo = mid+1
            else: hi = mid-1
        return best
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def mySqrt(self, x: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `lo, hi, best = 0, x, 0` — Compute or update the algorithm state; trace the new value on the displayed example.
- 4: `while lo <= hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 5: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 6: `if mid*mid <= x:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 7: `best = mid` — Compute or update the algorithm state; trace the new value on the displayed example.
- 8: `lo = mid+1` — Move the interval boundary; verify the true answer remains inside the new interval.
- 9: `else: hi = mid-1` — Handle the complementary case that did not satisfy the earlier condition.
- 10: `return best` — Finish with the value or status required by the question. Compare its type to the contract.


### H6 · LC 1482 — Minimum Number of Days to Make m Bouquets

**LeetCode:** https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/
**Difficulty:** Medium | **Syllabus:** Medium–advanced

**Question, plain English:** Need m bouquets of k adjacent flowers, blooming by chosen day; find minimum day, or -1 if impossible.

**Sample:** bloomDay=[1,10,3,10,2], m=3, k=1 → 3

**Recognize:** Minimum feasible day / adjacent run lengths

**Trace:** By day3, blooms at positions 0,2,4 allow 3 single-flower bouquets.

**Algorithm plan:** If m*k>n return -1. Count consecutive bloomed flowers and form bouquets without reusing flowers; binary search day.

**Edge cases:** Impossible size; k>1 adjacency; day exactly equals bloomDay.

**Blank reconstructed Python 3 starter:**

```python
class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints (progressive):** How does feasibility change as days increase? / Scan consecutive bloomed runs and reset on unbloomed. / Form bouquet after k consecutive available flowers, then reset count.

**PRIVATE instructor derivation:** If m*k>n return -1. Count consecutive bloomed flowers and form bouquets without reusing flowers; binary search day.

**Correctness invariant:** Every bouquet counted uses k distinct adjacent bloomed flowers.

**Complexity:** O(n log range(bloomDay)) time, O(1) space.

**Mistake to catch:** Counting all bloomed flowers without requiring adjacency.

**Complete solution:**

```python
class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m*k > len(bloomDay): return -1
        def feasible(day):
            bouquets = run = 0
            for bloom in bloomDay:
                if bloom <= day:
                    run += 1
                    if run == k:
                        bouquets += 1
                        run = 0
                else: run = 0
            return bouquets >= m
        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo+hi)//2
            if feasible(mid): hi = mid
            else: lo = mid+1
        return lo
```

**Explain lines:**
- 1: `class Solution:` — LeetCode will instantiate this class; keep the required class name.
- 2: `def minDays(self, bloomDay: List[int], m: int, k: int) -> int:` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 3: `if m*k > len(bloomDay): return -1` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 4: `def feasible(day):` — This is the method contract called by the LeetCode judge; inspect its parameters and return type.
- 5: `bouquets = run = 0` — Compute or update the algorithm state; trace the new value on the displayed example.
- 6: `for bloom in bloomDay:` — Process the next element or candidate. State what remains invariant after each iteration.
- 7: `if bloom <= day:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 8: `run += 1` — Compute or update the algorithm state; trace the new value on the displayed example.
- 9: `if run == k:` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 10: `bouquets += 1` — Compute or update the algorithm state; trace the new value on the displayed example.
- 11: `run = 0` — Compute or update the algorithm state; trace the new value on the displayed example.
- 12: `else: run = 0` — Handle the complementary case that did not satisfy the earlier condition.
- 13: `return bouquets >= m` — Finish with the value or status required by the question. Compare its type to the contract.
- 14: `lo, hi = min(bloomDay), max(bloomDay)` — Move the interval boundary; verify the true answer remains inside the new interval.
- 15: `while lo < hi:` — Repeat while the condition holds. Identify the progress measure that guarantees termination.
- 16: `mid = (lo+hi)//2` — Choose midpoint, then use a monotonic comparison to shrink the candidate interval.
- 17: `if feasible(mid): hi = mid` — Branch on this exact condition; ask students what happens on equality and at the boundary.
- 18: `else: lo = mid+1` — Handle the complementary case that did not satisfy the earlier condition.
- 19: `return lo` — Finish with the value or status required by the question. Compare its type to the contract.


## 36 self-contained micro-exercises (six per hour)

### H1 — Stack – Fundamentals

**H1 Q1 · Trace:** For s="([])", show stack after each character of bracket validation.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** After (: ["("]; after [: ["(", "["]; after ]: ["("]; after ): [] (empty).


**H1 Q2 · Predict:** For s="azxxzy", repeatedly delete equal adjacent letters. What survives?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** "ay" (xx cancel; zz then cancel).


**H1 Q3 · Debug:** An RPN solver pops a then b and computes a-b for tokens ["4","2","-"]. What goes wrong?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Pop order reversed: first 2 is b, then 4 is a; compute 4-2=2.


**H1 Q4 · Build:** Write pseudocode for matching ) when stack is empty. What happens?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Immediately return False; a closer has no matching opener.


**H1 Q5 · Predict:** Evaluate postfix tokens ["7","2","/","3","+"] with truncation toward zero.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 3 + 3 = 6.


**H1 Q6 · Transfer:** With scores [5,2], apply Baseball Game operations C,D,+. What are valid scores?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** After C [5]; D [5,10]; + [5,10,15].


### H2 — Stack – Applications

**H2 Q1 · Trace:** For nums2=[2,1,3] find next greater of each value in order.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 2→3, 1→3, 3→-1.


**H2 Q2 · Recognize:** Temperatures [70,70,71] need strict warmer distances. Write result.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** [2,1,0]; equal 70 does not resolve.


**H2 Q3 · Predict:** StockSpanner receives 50,50,45,60. What spans does next return?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** [1,2,1,4].


**H2 Q4 · Debug:** A Daily Temperatures stack stores only values; why can it not calculate correct distances?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** It needs indices: distance = current index minus earlier day index.


**H2 Q5 · Transfer:** For circular [3,1,2], write next greater values.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** [-1,2,3].


**H2 Q6 · Build:** Push MinStack values 3,1,1,2, then pop twice. What is getMin?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 1; remaining stack [3,1].


### H3 — Queue and Circular Queue

**H3 Q1 · Trace:** Queue capacity 2: enQueue(7),enQueue(8),deQueue(),enQueue(9). Front and Rear?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Front=8, Rear=9; third insert wraps to freed slot.


**H3 Q2 · Predict:** RecentCounter pings at 1,3001,3002. Count at 3002?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 2; t=1 falls below inclusive bound 2.


**H3 Q3 · Debug:** A circular queue checks only head==tail to tell full from empty. Why ambiguous?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Both may have same positions; track size or reserve a slot.


**H3 Q4 · Transfer:** Student preferences [1,1] and next sandwich 0. How many remain unable to eat?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 2: nobody wants type 0.


**H3 Q5 · Trace:** Deque capacity 3: insertLast(5), insertFront(2), deleteLast(). What is front?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 2.


**H3 Q6 · Recognize:** Two senate parties R and D, turns repeat cyclically. What structure holds upcoming turns?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Two queues of indices; earlier turn bans the other.


### H4 — Searching – Linear and Binary Search

**H4 Q1 · Trace:** Sorted [1,3,5,6], target=5: give lower-bound index.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 2.


**H4 Q2 · Predict:** Sorted [1,3,5,6], target=7: give insertion index.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 4, after the last item.


**H4 Q3 · Build:** Sorted [2,2,2,4], target=2: give first ≥2 and first >2 positions.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 0 and 3; target range [0,2].


**H4 Q4 · Debug:** A binary search on an absent value repeats mid rather than mid±1. What breaks?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** The interval may not shrink; infinite loop.


**H4 Q5 · Recognize:** Unsorted [7,1,9], find 1. Can ordinary binary search run directly?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** No. No sorted/monotonic predicate; use linear search or sort with index bookkeeping.


**H4 Q6 · Predict:** Is 25 a perfect square? What integer root proves it?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** True; 5 × 5 = 25.


### H5 — Binary Search – Variations

**H5 Q1 · Trace:** Sorted [2,3,4,7,11]; how many positives are missing up through 7 at index 3?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 7-(3+1)=3: 1,5,6.


**H5 Q2 · Predict:** For arr=[2,3,4,7,11], k=5, what is missing positive #5?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 9.


**H5 Q3 · Recognize:** First bad version is 4 of 7. What monotonic predicate enables binary search?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** isBadVersion(v) is False for 1..3 and True for 4..7.


**H5 Q4 · Debug:** Rotated [1,0,1,1,1], target=0; endpoints and mid can tie. What fix?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Trim duplicate bounds (lo++, hi--) when lo/mid/hi equal.


**H5 Q5 · Predict:** Sorted letters [c,f,j], target j: return smallest strictly greater with wrap.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** c.


**H5 Q6 · Transfer:** Sorted pairs [1,1,2,3,3] contain one singleton. What happens to even/odd pair alignment?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Singleton 2 at index 2; pairs after it start on odd indices.


### H6 — Binary Search on Answer

**H6 Q1 · Build:** Piles [3,6,7,11] at speed 4: calculate total Koko hours.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** ceil(3/4)+ceil(6/4)+ceil(7/4)+ceil(11/4)=1+2+2+3=8.


**H6 Q2 · Predict:** Same piles with h=8: is speed 3 feasible?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** No: hours=1+2+3+4=10 >8.


**H6 Q3 · Trace:** Ship weights [3,2,2,4,1,4] at capacity 6; simulate number of days.

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 3 days: [3,2], [2,4], [1,4].


**H6 Q4 · Recognize:** Minimize shipping capacity while meeting day limit: what is search interval?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** low=max(weights), high=sum(weights).


**H6 Q5 · Debug:** Bouquets need adjacent bloomed flowers. Why is counting total bloomed flowers insufficient?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** Unbloomed flowers separate runs; each bouquet needs k consecutive positions.


**H6 Q6 · Transfer:** Integer sqrt(10): greatest r such that r²≤10?

**Your answer:** ____________________________________________

**PRIVATE expected answer:** 3 (3²=9, 4²=16).


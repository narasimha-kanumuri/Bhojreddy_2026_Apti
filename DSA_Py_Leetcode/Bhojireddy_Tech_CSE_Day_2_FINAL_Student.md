# Bhojireddy Tech — CSE Day 2 — FINAL STUDENT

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


## 36 self-contained micro-exercises (six per hour)

### H1 — Stack – Fundamentals

**H1 Q1 · Trace:** For s="([])", show stack after each character of bracket validation.

**Your answer:** ____________________________________________


**H1 Q2 · Predict:** For s="azxxzy", repeatedly delete equal adjacent letters. What survives?

**Your answer:** ____________________________________________


**H1 Q3 · Debug:** An RPN solver pops a then b and computes a-b for tokens ["4","2","-"]. What goes wrong?

**Your answer:** ____________________________________________


**H1 Q4 · Build:** Write pseudocode for matching ) when stack is empty. What happens?

**Your answer:** ____________________________________________


**H1 Q5 · Predict:** Evaluate postfix tokens ["7","2","/","3","+"] with truncation toward zero.

**Your answer:** ____________________________________________


**H1 Q6 · Transfer:** With scores [5,2], apply Baseball Game operations C,D,+. What are valid scores?

**Your answer:** ____________________________________________


### H2 — Stack – Applications

**H2 Q1 · Trace:** For nums2=[2,1,3] find next greater of each value in order.

**Your answer:** ____________________________________________


**H2 Q2 · Recognize:** Temperatures [70,70,71] need strict warmer distances. Write result.

**Your answer:** ____________________________________________


**H2 Q3 · Predict:** StockSpanner receives 50,50,45,60. What spans does next return?

**Your answer:** ____________________________________________


**H2 Q4 · Debug:** A Daily Temperatures stack stores only values; why can it not calculate correct distances?

**Your answer:** ____________________________________________


**H2 Q5 · Transfer:** For circular [3,1,2], write next greater values.

**Your answer:** ____________________________________________


**H2 Q6 · Build:** Push MinStack values 3,1,1,2, then pop twice. What is getMin?

**Your answer:** ____________________________________________


### H3 — Queue and Circular Queue

**H3 Q1 · Trace:** Queue capacity 2: enQueue(7),enQueue(8),deQueue(),enQueue(9). Front and Rear?

**Your answer:** ____________________________________________


**H3 Q2 · Predict:** RecentCounter pings at 1,3001,3002. Count at 3002?

**Your answer:** ____________________________________________


**H3 Q3 · Debug:** A circular queue checks only head==tail to tell full from empty. Why ambiguous?

**Your answer:** ____________________________________________


**H3 Q4 · Transfer:** Student preferences [1,1] and next sandwich 0. How many remain unable to eat?

**Your answer:** ____________________________________________


**H3 Q5 · Trace:** Deque capacity 3: insertLast(5), insertFront(2), deleteLast(). What is front?

**Your answer:** ____________________________________________


**H3 Q6 · Recognize:** Two senate parties R and D, turns repeat cyclically. What structure holds upcoming turns?

**Your answer:** ____________________________________________


### H4 — Searching – Linear and Binary Search

**H4 Q1 · Trace:** Sorted [1,3,5,6], target=5: give lower-bound index.

**Your answer:** ____________________________________________


**H4 Q2 · Predict:** Sorted [1,3,5,6], target=7: give insertion index.

**Your answer:** ____________________________________________


**H4 Q3 · Build:** Sorted [2,2,2,4], target=2: give first ≥2 and first >2 positions.

**Your answer:** ____________________________________________


**H4 Q4 · Debug:** A binary search on an absent value repeats mid rather than mid±1. What breaks?

**Your answer:** ____________________________________________


**H4 Q5 · Recognize:** Unsorted [7,1,9], find 1. Can ordinary binary search run directly?

**Your answer:** ____________________________________________


**H4 Q6 · Predict:** Is 25 a perfect square? What integer root proves it?

**Your answer:** ____________________________________________


### H5 — Binary Search – Variations

**H5 Q1 · Trace:** Sorted [2,3,4,7,11]; how many positives are missing up through 7 at index 3?

**Your answer:** ____________________________________________


**H5 Q2 · Predict:** For arr=[2,3,4,7,11], k=5, what is missing positive #5?

**Your answer:** ____________________________________________


**H5 Q3 · Recognize:** First bad version is 4 of 7. What monotonic predicate enables binary search?

**Your answer:** ____________________________________________


**H5 Q4 · Debug:** Rotated [1,0,1,1,1], target=0; endpoints and mid can tie. What fix?

**Your answer:** ____________________________________________


**H5 Q5 · Predict:** Sorted letters [c,f,j], target j: return smallest strictly greater with wrap.

**Your answer:** ____________________________________________


**H5 Q6 · Transfer:** Sorted pairs [1,1,2,3,3] contain one singleton. What happens to even/odd pair alignment?

**Your answer:** ____________________________________________


### H6 — Binary Search on Answer

**H6 Q1 · Build:** Piles [3,6,7,11] at speed 4: calculate total Koko hours.

**Your answer:** ____________________________________________


**H6 Q2 · Predict:** Same piles with h=8: is speed 3 feasible?

**Your answer:** ____________________________________________


**H6 Q3 · Trace:** Ship weights [3,2,2,4,1,4] at capacity 6; simulate number of days.

**Your answer:** ____________________________________________


**H6 Q4 · Recognize:** Minimize shipping capacity while meeting day limit: what is search interval?

**Your answer:** ____________________________________________


**H6 Q5 · Debug:** Bouquets need adjacent bloomed flowers. Why is counting total bloomed flowers insufficient?

**Your answer:** ____________________________________________


**H6 Q6 · Transfer:** Integer sqrt(10): greatest r such that r²≤10?

**Your answer:** ____________________________________________


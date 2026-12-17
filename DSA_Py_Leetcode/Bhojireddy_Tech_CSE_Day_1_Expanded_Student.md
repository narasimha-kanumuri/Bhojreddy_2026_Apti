# Bhojireddy Tech — CSE Day 1 Expanded (Part A)

**Date:** 15 December 2026 · **Duration:** six 60-minute topics (3 h arrays + 3 h linked lists).
**Intended group:** CSE-B, Batch 2 · **Venue:** Internet Lab, West Block · **Trainer:** Narasimha Kanumuri.

> Syllabus association: the source assigns the trainer to CSE-B but does not explicitly attach Part A to that batch. The course uses Part A on your instruction.

> Source ambiguity: Day 1 first mandatory cell is printed `1,480,238`. Provisional interpretation LC 1480 + LC 238; confirm with programme organiser if needed.

> Starter template provenance: exact live editor snippets could not be fetched from LeetCode. Every scaffold below is a reconstructed Python3 class/method signature with an empty body. It is **not** labelled as verbatim LeetCode output. Verify the prefilled signature on the actual problem page.

## Part 0 — Shared coding foundations: teach once (inside Hour 1)

Class loop: **read contract → find the signal words → choose one invariant → trace → fill given starter → Run → debug → Submit**. For linked lists, LeetCode supplies `ListNode`; do not redefine it inside the editor.

### Foundation 1: LeetCode contract

**SAY:** Read the exact required return type: int, list, boolean or None. If the statement says in-place, alter the object, not a new one.

**ASK:** Ask: does the judge inspect a return value, an input object, or a linked-list node?

### Foundation 2: Method signature

**SAY:** LeetCode normally supplies class Solution and the method signature. Keep its name, parameters and types. Fill the body only.

**ASK:** Find `def ...(...) -> ...` and say aloud what each parameter means.

### Foundation 3: Python control flow

**SAY:** Review zero-based indexing, for/while, if, enumerate, return, and None identity. `pass` does not solve a problem.

**ASK:** Type a simple for loop that prints index and value locally.

### Foundation 4: Complexity

**SAY:** An O(n) scan touches each element once; two O(n) passes remain O(n). A nested full scan is commonly O(n²).

**ASK:** Count operations on arrays of 10 vs 100 items.

### Foundation 5: Arrays vs nodes

**SAY:** Array `nums[i]` is indexed. Linked-list `node.next` follows links. A Node is an object, not merely its numeric `val`.

**ASK:** Draw a 3-node chain with Next arrows.

### Foundation 6: Submission loop

**SAY:** Predict output, trace a tiny case, write the invariant, code using the given signature, Run, inspect failures, Submit. Confirm Accepted yourself.

**ASK:** Make student point to Accepted on their own account.

## Pattern recognition cheat sheet (teach once, refer back later)

| Pattern | Recognition words | How to begin | LC anchors |
|---|---|---|---|
| Cumulative / prefix | running sum, sum of a prefix | running total; prefix arrays | LC 1480 |
| Left-right aggregation | except self, no division | prefix and suffix products | LC 238 |
| Read/write pointers | remove in-place; return length | stable compaction into nums[:k] | LC 27 / 283 / 80 |
| Opposite pointers / reversals | reverse in-place, rotate | swap inward; rotate via reverses | LC 344 / 189 |
| Kadane | maximum contiguous sum | extend vs restart best subarray | LC 53 / 918 |
| Prefix frequency hash | count subarrays sum k; negatives | count earlier prefix of current-k | LC 560 |
| Complement hash | two indices sum target | lookup target-x | LC 1 |
| Best so far | one buy, later sell | minimum price encountered | LC 121 |
| Dummy + pointer reversal | reverse list, reverse segment, swap pair | preserve boundaries while changing links | LC 206 / 92 / 24 |
| Slow-fast pointers | middle, cycle | one moves 1, other 2 | LC 876 / 141 / 142 |
| Identity / distance align | intersection | shared object and path switching | LC 160 |
| Block boundary | reverse k group | find kth; reverse only complete groups | LC 25 |

## Part 1 — Concept teaching (no typing yet)

Teach only the new topic idea in each hour; invoke patterns already defined above rather than explaining them again. At each mandatory problem, do **read → clue → first move → board trace** before the coding lab.

| Hour | Topic | Required LeetCode | Remaining LeetCode |
|---|---|---|---|
| 1 | Arrays - Fundamentals | LC 1480, LC 238 | LC 1920, LC 1295 |
| 2 | Array Manipulation | LC 27, LC 283, LC 80 | LC 26, LC 344, LC 189 |
| 3 | Array Problem-Solving Patterns | LC 53, LC 560 | LC 1, LC 121, LC 918 |
| 4 | Linked Lists - Fundamentals | LC 92 | LC 876, LC 206, LC 21, LC 143 |
| 5 | Linked List - Advanced Operations | LC 160, LC 142 | LC 141, LC 234, LC 19 |
| 6 | Linked List Problem-Solving | LC 24 | LC 203, LC 83, LC 25 |

### Hour 1: Arrays - Fundamentals (00:00-01:00)

**SAY (new concept):** An array stores values in indexed positions. Contrast a prefix sum (addition) with prefix/suffix products (multiplication).

**MEMORY HOOK:** A row of buckets: the value at your bucket is built from every bucket except your own.

**ALGORITHM:** Linear traversal; running accumulator; left and right products. The answer for position i combines everything before and after i.

**Class objective:** Read indexed elements, accumulate a prefix, and exclude the current index without division.

**Working pace (adapt to actual student completion):**
- Minute 0-8: Orientation, baseline and array indexing
- Minute 8-17: Build the prefix mental model
- Minute 17-29: LC 1480: students code and submit
- Minute 29-35: Exclusion problem: use [1,2,3,4]
- Minute 35-55: LC 238: guided code, tests, submit
- Minute 55-60: Recap, complexity and transition

**Required question comprehension cues:**


#### LC 1480: Running Sum of 1D Array (Easy)

**READ:** Return an array where output[i] is the sum of values from 0 through i.

**SPOT:** “Running sum”, “prefix”, “cumulative” -> one evolving total.

**START:** Set running=0; loop and append it after adding each value.

**TRACE:** [1,2,3,4] -> [1,3,6,10]

**ASK:** Which total must persist across iterations?


#### LC 238: Product of Array Except Self (Medium)

**READ:** For each i, multiply every number except nums[i]; no division and linear time.

**SPOT:** “Except self”, “no division” -> left and right prefix products.

**START:** Reserve answer with ones; left pass then right pass.

**TRACE:** [1,2,3,4] -> [24,12,8,6]

**ASK:** Can each position combine left-side and right-side aggregates?

**RECAP:** Can you distinguish prefix sums from prefix products? Why does LC 238 forbid division?

**Rapid hands-on drills (first three live, last three homework; solutions only in teacher HTML):**

- H1-Q01 · Predict: Given nums=[4,-1,2], write every running sum.
- H1-Q02 · Spot the pattern: A question says “except index i, no division”. What do you precompute?
- H1-Q03 · Debug: Why does running=0 inside a for loop fail for cumulative sums?
- H1-Q04 · Code fragment: Write one for-loop that appends cumulative totals to out.
- H1-Q05 · Trace: For [2,0,3] compute each except-self product.
- H1-Q06 · Complexity: How many passes does prefix/suffix product need?


### Hour 2: Array Manipulation (01:00-02:00)

**SAY (new concept):** The returned length often matters more than the unused tail. Keep a write pointer for the part of the array that is already valid.

**MEMORY HOOK:** A conveyor belt: inspect each item, and place valid items in the next approved slot.

**ALGORITHM:** Read/write two-pointer pattern; stable compaction; sorted-array duplicate counts.

**Class objective:** Modify in-place with a write pointer and preserve the required prefix.

**Working pace (adapt to actual student completion):**
- Minute 0-8: Recap and array in-place contract
- Minute 8-20: LC 27: one write pointer
- Minute 20-36: LC 283: stable zero compaction
- Minute 36-54: LC 80: allow at most two equal values
- Minute 54-60: Check sorted and all-zero edge cases

**Required question comprehension cues:**


#### LC 27: Remove Element (Easy)

**READ:** Remove all occurrences of val in-place; return the count of kept entries.

**SPOT:** “In-place”, “return k”, “order flexible” -> read/write pointer.

**START:** Start write=0; scan each x; write only when x!=val.

**TRACE:** [3,2,2,3], val=3 -> k=2, prefix [2,2]

**ASK:** What part of the array is valid after each iteration?


#### LC 283: Move Zeroes (Easy)

**READ:** Move all zeroes to the end of the same array; preserve nonzero order.

**SPOT:** “In-place”, “stable”, “move” -> compact nonzero prefix then pad zeroes.

**START:** Write nonzero values forward, fill tail with zeroes.

**TRACE:** [0,1,0,3,12] -> [1,3,12,0,0]

**ASK:** Why can you overwrite early zeroes safely?


#### LC 80: Remove Duplicates from Sorted Array II (Medium)

**READ:** Sorted array; keep no more than two copies of each distinct value; return k.

**SPOT:** “Sorted” + “at most two” -> compare with kept item two behind.

**START:** If write<2 or x!=nums[write-2], keep x.

**TRACE:** [1,1,1,2,2,3] -> k=5

**ASK:** Why compare against written values, not original read positions?

**RECAP:** What does nums[:k] mean? Why is moving zeroes stable, and why does LC 80 rely on a sorted array?

**Rapid hands-on drills (first three live, last three homework; solutions only in teacher HTML):**

- H2-Q01 · Predict: After removeElement([1,2,1,3],1), what is k and the valid prefix?
- H2-Q02 · Invariant: Define nums[:write] during a write-pointer pass.
- H2-Q03 · Debug: What is wrong with returning a new array for LC 283?
- H2-Q04 · Trace: Move zeroes in [0,0,5,0,2].
- H2-Q05 · Pattern choice: Sorted [1,1,1,2]; allow two of each. Compare x with which prior slot?
- H2-Q06 · Code fragment: Write the if guard for LC 80 keeping no more than two.


### Hour 3: Array Problem-Solving Patterns (02:00-03:00)

**SAY (new concept):** Not every subarray question has the same pattern. Maximum sum and number of subarrays summing to k need different tools.

**MEMORY HOOK:** Kadane keeps or discards yesterday’s baggage; prefix frequency counts prior checkpoints that make today’s target.

**ALGORITHM:** Kadane: best sum ending here; running prefix + hash frequency: count prior prefixes equal current-k.

**Class objective:** Choose Kadane for maximum contiguous sum; choose prefix-frequency hashing for exact target sum.

**Working pace (adapt to actual student completion):**
- Minute 0-7: Recap arrays and subarrays
- Minute 7-16: Kadane decision: extend or restart
- Minute 16-31: LC 53: code and submit
- Minute 31-39: Prefix-difference identity
- Minute 39-55: LC 560: code and submit
- Minute 55-60: Trace a negative-number example

**Required question comprehension cues:**


#### LC 53: Maximum Subarray (Medium)

**READ:** Return maximum sum over a nonempty contiguous subarray.

**SPOT:** “Maximum contiguous sum” -> Kadane extend/restart.

**START:** Initial best=first element; each x: curr=max(x,curr+x).

**TRACE:** [-2,1,-3,4,-1,2,1,-5,4] -> 6

**ASK:** What if every element is negative?


#### LC 560: Subarray Sum Equals K (Medium)

**READ:** Count contiguous subarrays whose sum equals k; negative numbers allowed.

**SPOT:** “Count subarrays with exact sum” and negatives -> prefix-sum frequency map.

**START:** Seed freq[0]=1; for each prefix count prior prefix-k.

**TRACE:** [1,1,1],k=2 -> 2

**ASK:** Why can one prefix produce multiple valid subarrays?

**RECAP:** Why does a sliding window fail for LC 560 when negatives exist? What invariant does Kadane maintain?

**Rapid hands-on drills (first three live, last three homework; solutions only in teacher HTML):**

- H3-Q01 · Pattern choice: “Maximum sum contiguous” means which pattern?
- H3-Q02 · Counterexample: Why is a simple sliding window unreliable when negative values appear?
- H3-Q03 · Trace: For [-4,-2,-3], what is the max nonempty subarray sum?
- H3-Q04 · Prefix identity: If current prefix is 7 and k=3, which prior prefix is needed?
- H3-Q05 · Debug: Why seed freq[0]=1 for LC 560?
- H3-Q06 · Code fragment: Write the dictionary increment for prefix frequency.


### Hour 4: Linked Lists - Fundamentals (03:00-04:00)

**SAY (new concept):** Nodes live at separate addresses; each node points to the next node. Changing values is not changing links.

**MEMORY HOOK:** Train coaches attached by couplers: keep a safe coupler before you rearrange the middle carriages.

**ALGORITHM:** Dummy head; walk to node before left; repeatedly move the node after the reversal tail to the front of the segment.

**Class objective:** Navigate next pointers; reverse a bounded portion safely.

**Working pace (adapt to actual student completion):**
- Minute 0-10: Array vs linked list; draw nodes
- Minute 10-21: Reverse-three-nodes board demo; dummy node
- Minute 21-29: Trace left=2, right=4
- Minute 29-54: LC 92: implement and submit
- Minute 54-60: Check head reversal and no-op cases

**Required question comprehension cues:**


#### LC 92: Reverse Linked List II (Medium)

**READ:** Reverse just nodes at 1-based positions left..right, including possibly head.

**SPOT:** “Reverse a portion” -> dummy before left + in-place front insertion.

**START:** Set prev before left, curr at left, move curr.next to the front.

**TRACE:** [1,2,3,4,5],2,4 -> [1,4,3,2,5]

**ASK:** What connects untouched prefix to reversed group?

**RECAP:** What must stay connected to the untouched prefix and suffix? When is a dummy head useful?

**Rapid hands-on drills (first three live, last three homework; solutions only in teacher HTML):**

- H4-Q01 · Predict: How does 1->2->3->None change when reversed?
- H4-Q02 · Concept: What does dummy.next refer to before and after a head-changing operation?
- H4-Q03 · Trace: Reverse positions 2 to 3 of [1,2,3,4].
- H4-Q04 · Debug: Why save curr.next before reassigning curr.next?
- H4-Q05 · Code fragment: Write the three-state pointer reversal: next, redirect, advance.
- H4-Q06 · Edge: What if left=right in LC 92?


### Hour 5: Linked List - Advanced Operations (04:00-05:00)

**SAY (new concept):** Two lists intersect only when they share the same actual node. A cycle is detected through pointer movement, not visited value comparisons.

**MEMORY HOOK:** Intersection runners take equal total routes; cycle runners share a circular track and meet.

**ALGORITHM:** Intersection: two runners switch to the other head. Cycle entry: Floyd slow/fast meet, then reset one runner.

**Class objective:** Distinguish shared node identity from equal values, and locate a cycle entry.

**Working pace (adapt to actual student completion):**
- Minute 0-8: Recap next pointers and identity
- Minute 8-23: LC 160: trace switching heads
- Minute 23-30: Cycle versus no-cycle diagram
- Minute 30-53: LC 142: Floyd detect and find entry
- Minute 53-60: Submit both and recap null cases

**Required question comprehension cues:**


#### LC 160: Intersection of Two Linked Lists (Easy)

**READ:** Return shared ListNode object, or None; equal data is not intersection.

**SPOT:** “Same tail/shared node” -> pointer identity and path switching.

**START:** Pointer a walks A then B, b walks B then A, until a is b.

**TRACE:** Different prefixes with common tail -> return common node

**ASK:** How does switching lists equalise total walking distance?


#### LC 142: Linked List Cycle II (Medium)

**READ:** Return the cycle-entry ListNode, or None if no cycle.

**SPOT:** “Find entry of a cycle” -> Floyd detect then reset one pointer.

**START:** After slow-fast meet, move pointer from head and meeting one step each.

**TRACE:** 3 -> 2 -> 0 -> -4 -> 2 returns node 2

**ASK:** Why is first collision not necessarily the entry?

**RECAP:** Equal values are not necessarily the same node. Why do the two runners in LC 160 eventually align?

**Rapid hands-on drills (first three live, last three homework; solutions only in teacher HTML):**

- H5-Q01 · Identity: Can nodes with equal values prove intersection?
- H5-Q02 · Trace: What does two-list switching equalise?
- H5-Q03 · Cycle: If fast reaches None, what do we conclude?
- H5-Q04 · Debug: Why not return Floyd’s first collision node for LC 142?
- H5-Q05 · Edge: A one-node list points to itself; is the cycle entry head?
- H5-Q06 · Code fragment: Give the loop safety test before fast.next.next.


### Hour 6: Linked List Problem-Solving (05:00-06:00)

**SAY (new concept):** Pointer updates should always protect the remainder of the list before changing links.

**MEMORY HOOK:** Switch the order of two adjacent train cars while keeping both ends of the train connected.

**ALGORITHM:** At each pair: prev -> first -> second -> rest becomes prev -> second -> first -> rest; then advance prev.

**Class objective:** Rewire adjacent nodes using a dummy head without swapping values.

**Working pace (adapt to actual student completion):**
- Minute 0-8: Recap dummy nodes and rewiring
- Minute 8-20: Trace one pair and store next pointers
- Minute 20-47: LC 24: code, test odd/even and submit
- Minute 47-54: Exit check on all six patterns
- Minute 54-60: Assign remaining practice in priority order

**Required question comprehension cues:**


#### LC 24: Swap Nodes in Pairs (Medium)

**READ:** Swap each adjacent pair of nodes without swapping their values.

**SPOT:** “Swap nodes in pairs” -> dummy + local 3-link rewire.

**START:** Save first, second, and second.next, then reconnect.

**TRACE:** [1,2,3,4,5] -> [2,1,4,3,5]

**ASK:** Which link preserves the remainder of the list?

**RECAP:** Why store second.next before rewiring? What happens to the last node when length is odd?

**Rapid hands-on drills (first three live, last three homework; solutions only in teacher HTML):**

- H6-Q01 · Trace: Swap adjacent pairs in [1,2,3].
- H6-Q02 · Invariant: What does prev point to before swapping a pair?
- H6-Q03 · Debug: Which pointer must be saved before rewiring second.next?
- H6-Q04 · Code fragment: Write three reconnection links for first and second.
- H6-Q05 · Edge: What happens to a last unpaired node?
- H6-Q06 · Transfer: What makes reversing k nodes harder than swapping pairs?

## Part 2 — Coding lab: mandatory questions first

Each question has a read-first guide, signature-compatible Python3 blank starter and guided blank scaffold. Instructor answer code is present in the private teacher site and in the optional **Instructor answer appendix** below. Students should attempt independently, run edge cases, then submit on LeetCode.


### LC 1480 — Running Sum of 1D Array (Easy)

**LeetCode:** https://leetcode.com/problems/running-sum-of-1d-array/

**Contract:** Return an array where output[i] is the sum of values from 0 through i.

**Recognition:** “Running sum”, “prefix”, “cumulative” -> one evolving total.

**Start here:** Set running=0; loop and append it after adding each value.

**Algorithm:** Maintain run = sum of values seen so far; append or update answer for every index.

**Time / extra space:** O(n) time, O(n) result space (or O(1) auxiliary for in-place).

**Test to predict:** [1,2,3,4] -> [1,3,6,10]

**Error trap:** Resetting the accumulator each iteration.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        # PATTERN: “Running sum”, “prefix”, “cumulative” -> one evolving total.
        # FIRST MOVE: Set running=0; loop and append it after adding each value.
        # TRY: [1,2,3,4] -> [1,3,6,10]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 238 — Product of Array Except Self (Medium)

**LeetCode:** https://leetcode.com/problems/product-of-array-except-self/

**Contract:** For each i, multiply every number except nums[i]; no division and linear time.

**Recognition:** “Except self”, “no division” -> left and right prefix products.

**Start here:** Reserve answer with ones; left pass then right pass.

**Algorithm:** First pass writes product of elements left of i; second pass multiplies product of elements right of i.

**Time / extra space:** O(n) time, O(1) auxiliary space excluding output.

**Test to predict:** [1,2,3,4] -> [24,12,8,6]

**Error trap:** Using division (breaks zeros and violates the constraint).

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # PATTERN: “Except self”, “no division” -> left and right prefix products.
        # FIRST MOVE: Reserve answer with ones; left pass then right pass.
        # TRY: [1,2,3,4] -> [24,12,8,6]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 27 — Remove Element (Easy)

**LeetCode:** https://leetcode.com/problems/remove-element/

**Contract:** Remove all occurrences of val in-place; return the count of kept entries.

**Recognition:** “In-place”, “return k”, “order flexible” -> read/write pointer.

**Start here:** Start write=0; scan each x; write only when x!=val.

**Algorithm:** For each item not equal to val, write it to nums[write] and increment write.

**Time / extra space:** O(n) time, O(1) extra space.

**Test to predict:** [3,2,2,3], val=3 -> k=2, prefix [2,2]

**Error trap:** Returning the array instead of the integer k.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # PATTERN: “In-place”, “return k”, “order flexible” -> read/write pointer.
        # FIRST MOVE: Start write=0; scan each x; write only when x!=val.
        # TRY: [3,2,2,3], val=3 -> k=2, prefix [2,2]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 283 — Move Zeroes (Easy)

**LeetCode:** https://leetcode.com/problems/move-zeroes/

**Contract:** Move all zeroes to the end of the same array; preserve nonzero order.

**Recognition:** “In-place”, “stable”, “move” -> compact nonzero prefix then pad zeroes.

**Start here:** Write nonzero values forward, fill tail with zeroes.

**Algorithm:** Copy nonzero values forward, then fill remaining cells with zero.

**Time / extra space:** O(n) time, O(1) space.

**Test to predict:** [0,1,0,3,12] -> [1,3,12,0,0]

**Error trap:** Returning a new list: LeetCode expects in-place mutation and None.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # PATTERN: “In-place”, “stable”, “move” -> compact nonzero prefix then pad zeroes.
        # FIRST MOVE: Write nonzero values forward, fill tail with zeroes.
        # TRY: [0,1,0,3,12] -> [1,3,12,0,0]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 80 — Remove Duplicates from Sorted Array II (Medium)

**LeetCode:** https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

**Contract:** Sorted array; keep no more than two copies of each distinct value; return k.

**Recognition:** “Sorted” + “at most two” -> compare with kept item two behind.

**Start here:** If write<2 or x!=nums[write-2], keep x.

**Algorithm:** Write x when fewer than two items kept or x != nums[write-2].

**Time / extra space:** O(n) time, O(1) space.

**Test to predict:** [1,1,1,2,2,3] -> k=5

**Error trap:** Comparing with nums[read-2] instead of the compacted prefix.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # PATTERN: “Sorted” + “at most two” -> compare with kept item two behind.
        # FIRST MOVE: If write<2 or x!=nums[write-2], keep x.
        # TRY: [1,1,1,2,2,3] -> k=5
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 53 — Maximum Subarray (Medium)

**LeetCode:** https://leetcode.com/problems/maximum-subarray/

**Contract:** Return maximum sum over a nonempty contiguous subarray.

**Recognition:** “Maximum contiguous sum” -> Kadane extend/restart.

**Start here:** Initial best=first element; each x: curr=max(x,curr+x).

**Algorithm:** At each x: best_ending_here = max(x, best_ending_here+x); update global best.

**Time / extra space:** O(n) time, O(1) space.

**Test to predict:** [-2,1,-3,4,-1,2,1,-5,4] -> 6

**Error trap:** Starting best at 0 (incorrect for all-negative arrays).

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # PATTERN: “Maximum contiguous sum” -> Kadane extend/restart.
        # FIRST MOVE: Initial best=first element; each x: curr=max(x,curr+x).
        # TRY: [-2,1,-3,4,-1,2,1,-5,4] -> 6
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 560 — Subarray Sum Equals K (Medium)

**LeetCode:** https://leetcode.com/problems/subarray-sum-equals-k/

**Contract:** Count contiguous subarrays whose sum equals k; negative numbers allowed.

**Recognition:** “Count subarrays with exact sum” and negatives -> prefix-sum frequency map.

**Start here:** Seed freq[0]=1; for each prefix count prior prefix-k.

**Algorithm:** If prefix_now-prefix_before = k, add frequency of prefix_now-k; store each prefix after counting.

**Time / extra space:** O(n) average time, O(n) space.

**Test to predict:** [1,1,1],k=2 -> 2

**Error trap:** Using a variable-size sliding window, which fails with negatives.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # PATTERN: “Count subarrays with exact sum” and negatives -> prefix-sum frequency map.
        # FIRST MOVE: Seed freq[0]=1; for each prefix count prior prefix-k.
        # TRY: [1,1,1],k=2 -> 2
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 92 — Reverse Linked List II (Medium)

**LeetCode:** https://leetcode.com/problems/reverse-linked-list-ii/

**Contract:** Reverse just nodes at 1-based positions left..right, including possibly head.

**Recognition:** “Reverse a portion” -> dummy before left + in-place front insertion.

**Start here:** Set prev before left, curr at left, move curr.next to the front.

**Algorithm:** Dummy node; move prev to node before left; repeatedly extract curr.next and insert after prev.

**Time / extra space:** O(n) time, O(1) space.

**Test to predict:** [1,2,3,4,5],2,4 -> [1,4,3,2,5]

**Error trap:** Forgetting to reconnect the reversed portion to the original suffix.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # PATTERN: “Reverse a portion” -> dummy before left + in-place front insertion.
        # FIRST MOVE: Set prev before left, curr at left, move curr.next to the front.
        # TRY: [1,2,3,4,5],2,4 -> [1,4,3,2,5]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 160 — Intersection of Two Linked Lists (Easy)

**LeetCode:** https://leetcode.com/problems/intersection-of-two-linked-lists/

**Contract:** Return shared ListNode object, or None; equal data is not intersection.

**Recognition:** “Same tail/shared node” -> pointer identity and path switching.

**Start here:** Pointer a walks A then B, b walks B then A, until a is b.

**Algorithm:** Walk A then B, and B then A; the runners travel equal total length and meet or both reach None.

**Time / extra space:** O(m+n) time, O(1) space.

**Test to predict:** Different prefixes with common tail -> return common node

**Error trap:** Comparing node values instead of object identity.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # PATTERN: “Same tail/shared node” -> pointer identity and path switching.
        # FIRST MOVE: Pointer a walks A then B, b walks B then A, until a is b.
        # TRY: Different prefixes with common tail -> return common node
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 142 — Linked List Cycle II (Medium)

**LeetCode:** https://leetcode.com/problems/linked-list-cycle-ii/

**Contract:** Return the cycle-entry ListNode, or None if no cycle.

**Recognition:** “Find entry of a cycle” -> Floyd detect then reset one pointer.

**Start here:** After slow-fast meet, move pointer from head and meeting one step each.

**Algorithm:** Detect slow/fast meeting; reset one pointer to head, then move both one step until they meet at entry.

**Time / extra space:** O(n) time, O(1) space.

**Test to predict:** 3 -> 2 -> 0 -> -4 -> 2 returns node 2

**Error trap:** Returning the first fast/slow meeting node instead of the cycle entry.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # PATTERN: “Find entry of a cycle” -> Floyd detect then reset one pointer.
        # FIRST MOVE: After slow-fast meet, move pointer from head and meeting one step each.
        # TRY: 3 -> 2 -> 0 -> -4 -> 2 returns node 2
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 24 — Swap Nodes in Pairs (Medium)

**LeetCode:** https://leetcode.com/problems/swap-nodes-in-pairs/

**Contract:** Swap each adjacent pair of nodes without swapping their values.

**Recognition:** “Swap nodes in pairs” -> dummy + local 3-link rewire.

**Start here:** Save first, second, and second.next, then reconnect.

**Algorithm:** With a dummy, identify first and second, connect prev to second, first to rest, second to first.

**Time / extra space:** O(n) time, O(1) space.

**Test to predict:** [1,2,3,4,5] -> [2,1,4,3,5]

**Error trap:** Swapping values rather than nodes or losing the remainder.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # PATTERN: “Swap nodes in pairs” -> dummy + local 3-link rewire.
        # FIRST MOVE: Save first, second, and second.next, then reconnect.
        # TRY: [1,2,3,4,5] -> [2,1,4,3,5]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```

## Part 3 — Remaining LeetCode practice (after required)

All 18 additional source-listed questions, grouped under their original Day 1 TOC hour. Not additional required in-class submissions.


### Remaining · Hour 1: Arrays - Fundamentals

### LC 1920 — Build Array from Permutation (Easy)

**LeetCode:** https://leetcode.com/problems/build-array-from-permutation/

**Contract:** Input is a zero-based permutation. Output must be a new array where ans[i] = nums[nums[i]].

**Recognition:** When a question explicitly says ans[i] = nums[nums[i]], recognise direct indexed lookup.

**Start here:** Read the inner index nums[i], then fetch nums[that_index].

**Algorithm:** Loop i from 0 to n-1; get index=nums[i]; append nums[index] to result.

**Time / extra space:** O(n) time; O(n) result space.

**Test to predict:** nums=[0,2,1,5,3,4] -> [0,1,2,4,5,3]

**Error trap:** Overwriting nums while still needing original positions.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        # PATTERN: When a question explicitly says ans[i] = nums[nums[i]], recognise direct indexed lookup.
        # FIRST MOVE: Read the inner index nums[i], then fetch nums[that_index].
        # TRY: nums=[0,2,1,5,3,4] -> [0,1,2,4,5,3]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 1295 — Find Numbers with Even Number of Digits (Easy)

**LeetCode:** https://leetcode.com/problems/find-numbers-with-even-number-of-digits/

**Contract:** Count array elements whose decimal digit count is even; return a single integer.

**Recognition:** “How many elements satisfy a condition?” means traverse, test, increment.

**Start here:** For each positive integer x, measure len(str(x)), test parity.

**Algorithm:** For each number determine its decimal length; add 1 to count only when length is even.

**Time / extra space:** O(n·d) digit conversions; O(d) conversion storage where d is max decimal digits.

**Test to predict:** [12,345,2,6,7896] -> 2

**Error trap:** Counting even-valued numbers rather than even-number-of-digits.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        # PATTERN: “How many elements satisfy a condition?” means traverse, test, increment.
        # FIRST MOVE: For each positive integer x, measure len(str(x)), test parity.
        # TRY: [12,345,2,6,7896] -> 2
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### Remaining · Hour 2: Array Manipulation

### LC 26 — Remove Duplicates from Sorted Array (Easy)

**LeetCode:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/

**Contract:** Sorted input; keep one copy of each distinct value in nums[:k]; return k.

**Recognition:** “In-place” and “return k” trigger a write-pointer invariant.

**Start here:** Keep the first element, then copy a value only when different from the latest retained one.

**Algorithm:** Since sorted, the retained prefix ends with last unique value. Copy each newly different value to write slot.

**Time / extra space:** O(n) time; O(1) auxiliary space.

**Test to predict:** [1,1,2] -> k=2, nums[:2]=[1,2]

**Error trap:** Returning a new list rather than k.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # PATTERN: “In-place” and “return k” trigger a write-pointer invariant.
        # FIRST MOVE: Keep the first element, then copy a value only when different from the latest retained one.
        # TRY: [1,1,2] -> k=2, nums[:2]=[1,2]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 344 — Reverse String (Easy)

**LeetCode:** https://leetcode.com/problems/reverse-string/

**Contract:** Input is an array of single-character strings; mutate it in-place and return None.

**Recognition:** “Reverse in-place” suggests left/right pointer swapping.

**Start here:** Put pointers at both ends; swap and move inward.

**Algorithm:** Swap s[left] and s[right], then advance both toward center; no return list.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** ["h","e","l","l","o"] -> ["o","l","l","e","h"]

**Error trap:** Returning s[::-1] instead of mutating s.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def reverseString(self, s: List[str]) -> None:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def reverseString(self, s: List[str]) -> None:
        # PATTERN: “Reverse in-place” suggests left/right pointer swapping.
        # FIRST MOVE: Put pointers at both ends; swap and move inward.
        # TRY: ["h","e","l","l","o"] -> ["o","l","l","e","h"]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 189 — Rotate Array (Medium)

**LeetCode:** https://leetcode.com/problems/rotate-array/

**Contract:** Rotate right by k positions in-place; k can exceed length.

**Recognition:** “Rotate” plus O(1) space suggests 3 reversals.

**Start here:** Reduce k modulo n, reverse whole array, reverse first k, reverse the remainder.

**Algorithm:** Compute k modulo length; reverse full list; reverse first k; reverse rest.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,2,3,4,5,6,7], k=3 -> [5,6,7,1,2,3,4]

**Error trap:** Rotating left by accident or forgetting k %= n.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        # PATTERN: “Rotate” plus O(1) space suggests 3 reversals.
        # FIRST MOVE: Reduce k modulo n, reverse whole array, reverse first k, reverse the remainder.
        # TRY: [1,2,3,4,5,6,7], k=3 -> [5,6,7,1,2,3,4]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### Remaining · Hour 3: Array Problem-Solving Patterns

### LC 1 — Two Sum (Easy)

**LeetCode:** https://leetcode.com/problems/two-sum/

**Contract:** Return indices of two distinct positions whose values add to target.

**Recognition:** “Find a pair matching target in an unsorted array” suggests complement lookup.

**Start here:** For each x, check if target-x was seen previously; then remember x.

**Algorithm:** For each index check target-x in previously seen map; if found return prior and current indices.

**Time / extra space:** O(n) average time; O(n) hashmap space.

**Test to predict:** [2,7,11,15], target=9 -> [0,1]

**Error trap:** Returning values instead of indices or storing current x before matching.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # PATTERN: “Find a pair matching target in an unsorted array” suggests complement lookup.
        # FIRST MOVE: For each x, check if target-x was seen previously; then remember x.
        # TRY: [2,7,11,15], target=9 -> [0,1]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 121 — Best Time to Buy and Sell Stock (Easy)

**LeetCode:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

**Contract:** One buy must occur before one sell; return maximum nonnegative profit.

**Recognition:** “Buy before sell” suggests tracking minimum encountered so far.

**Start here:** Maintain earliest cheapest price and maximum difference to current price.

**Algorithm:** For each day compare selling today with the cheapest earlier price; update minimum afterward.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [7,1,5,3,6,4] -> 5; [7,6,4,3,1] -> 0

**Error trap:** Taking global min and max without preserving time order.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # PATTERN: “Buy before sell” suggests tracking minimum encountered so far.
        # FIRST MOVE: Maintain earliest cheapest price and maximum difference to current price.
        # TRY: [7,1,5,3,6,4] -> 5; [7,6,4,3,1] -> 0
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 918 — Maximum Sum Circular Subarray (Medium)

**LeetCode:** https://leetcode.com/problems/maximum-sum-circular-subarray/

**Contract:** Find max sum of a nonempty subarray on a circular array, without reusing an index.

**Recognition:** “Circular maximum contiguous sum” means max(normal Kadane, total minus minimum subarray).

**Start here:** Compute normal max and min subarray sums; if all values negative, return normal max.

**Algorithm:** Find maximum ordinary subarray, minimum ordinary subarray and total; max(maxsum,total-minsum), except all-negative.

**Time / extra space:** O(n) time; O(1) auxiliary space.

**Test to predict:** [5,-3,5] -> 10; [-3,-2,-3] -> -2

**Error trap:** Returning 0 for all-negative input.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # PATTERN: “Circular maximum contiguous sum” means max(normal Kadane, total minus minimum subarray).
        # FIRST MOVE: Compute normal max and min subarray sums; if all values negative, return normal max.
        # TRY: [5,-3,5] -> 10; [-3,-2,-3] -> -2
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### Remaining · Hour 4: Linked Lists - Fundamentals

### LC 876 — Middle of the Linked List (Easy)

**LeetCode:** https://leetcode.com/problems/middle-of-the-linked-list/

**Contract:** Return the middle node; if two middles, return the second.

**Recognition:** “Middle” in one pass suggests slow/fast pointers.

**Start here:** Advance slow one node and fast two nodes each loop.

**Algorithm:** Initialize slow and fast at head, move slow one and fast two until fast runs out.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,2,3,4,5,6] -> node with value 4

**Error trap:** Returning the first middle for even length.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # PATTERN: “Middle” in one pass suggests slow/fast pointers.
        # FIRST MOVE: Advance slow one node and fast two nodes each loop.
        # TRY: [1,2,3,4,5,6] -> node with value 4
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 206 — Reverse Linked List (Easy)

**LeetCode:** https://leetcode.com/problems/reverse-linked-list/

**Contract:** Reverse every link of a singly linked list; return the new head.

**Recognition:** “Reverse linked list” implies pointer reversal, not value swaps.

**Start here:** Keep prev, curr, next; save next before redirecting curr.next.

**Algorithm:** Store next before reversing curr.next; advance prev and curr through the list.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** 1 -> 2 -> 3 -> None becomes 3 -> 2 -> 1 -> None

**Error trap:** Losing the remaining chain by overwriting curr.next before saving it.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # PATTERN: “Reverse linked list” implies pointer reversal, not value swaps.
        # FIRST MOVE: Keep prev, curr, next; save next before redirecting curr.next.
        # TRY: 1 -> 2 -> 3 -> None becomes 3 -> 2 -> 1 -> None
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 21 — Merge Two Sorted Lists (Easy)

**LeetCode:** https://leetcode.com/problems/merge-two-sorted-lists/

**Contract:** Merge two already sorted linked lists by reusing nodes.

**Recognition:** “Two sorted lists, merge” implies a dummy tail and compare heads.

**Start here:** Attach smaller current node to tail; advance its source list.

**Algorithm:** Create dummy and tail; append smaller head node until a list ends; attach unconsumed tail.

**Time / extra space:** O(m+n) time; O(1) auxiliary space.

**Test to predict:** [1,2,4] and [1,3,4] -> [1,1,2,3,4,4]

**Error trap:** Forgetting to attach leftover nodes.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # PATTERN: “Two sorted lists, merge” implies a dummy tail and compare heads.
        # FIRST MOVE: Attach smaller current node to tail; advance its source list.
        # TRY: [1,2,4] and [1,3,4] -> [1,1,2,3,4,4]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 143 — Reorder List (Medium)

**LeetCode:** https://leetcode.com/problems/reorder-list/

**Contract:** Reorder nodes L0, Ln, L1, Ln-1, ... in-place without changing node values.

**Recognition:** “Alternate front and back” on singly linked list -> find middle, reverse second half, weave.

**Start here:** Split near middle, reverse right half, interleave nodes.

**Algorithm:** Locate middle; disconnect; reverse second half; alternate nodes from both halves.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,2,3,4,5] -> [1,5,2,4,3]

**Error trap:** Failing to disconnect halves before weaving (can form a cycle).

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # PATTERN: “Alternate front and back” on singly linked list -> find middle, reverse second half, weave.
        # FIRST MOVE: Split near middle, reverse right half, interleave nodes.
        # TRY: [1,2,3,4,5] -> [1,5,2,4,3]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### Remaining · Hour 5: Linked List - Advanced Operations

### LC 141 — Linked List Cycle (Easy)

**LeetCode:** https://leetcode.com/problems/linked-list-cycle/

**Contract:** Return only whether a cycle exists, not its entry node.

**Recognition:** “Cycle?” suggests Floyd slow/fast pointer detection.

**Start here:** Move slow one and fast two; return True if identical nodes meet.

**Algorithm:** Move fast two and slow one: identity meeting means cycle; fast reaching end means none.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** tail -> second node yields True; finite 1->2->None yields False

**Error trap:** Using node values instead of object identity.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # PATTERN: “Cycle?” suggests Floyd slow/fast pointer detection.
        # FIRST MOVE: Move slow one and fast two; return True if identical nodes meet.
        # TRY: tail -> second node yields True; finite 1->2->None yields False
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 234 — Palindrome Linked List (Easy)

**LeetCode:** https://leetcode.com/problems/palindrome-linked-list/

**Contract:** Determine whether linked-list values read the same forward and backward.

**Recognition:** “Palindrome linked list” suggests middle + reverse second half + compare.

**Start here:** Find middle; skip middle node when odd; reverse second half and compare.

**Algorithm:** Find middle, reverse the second half, compare values until shorter half ends.

**Time / extra space:** O(n) time; O(1) auxiliary space; shown solution does not restore input links.

**Test to predict:** [1,2,2,1] -> True; [1,2] -> False

**Error trap:** Comparing two halves without skipping odd-length center.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # PATTERN: “Palindrome linked list” suggests middle + reverse second half + compare.
        # FIRST MOVE: Find middle; skip middle node when odd; reverse second half and compare.
        # TRY: [1,2,2,1] -> True; [1,2] -> False
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 19 — Remove Nth Node From End of List (Medium)

**LeetCode:** https://leetcode.com/problems/remove-nth-node-from-end-of-list/

**Contract:** Remove nth node counting from tail and return potentially new head.

**Recognition:** “Nth from end in one pass” means gap of n nodes, with dummy to handle head deletion.

**Start here:** Start both at dummy; move fast n+1 steps, then both to the end.

**Algorithm:** From dummy, advance fast n+1 steps then move both; unlink slow.next.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,2,3,4,5], n=2 -> [1,2,3,5]

**Error trap:** Using only n-step gap from dummy without adjusting predecessor.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # PATTERN: “Nth from end in one pass” means gap of n nodes, with dummy to handle head deletion.
        # FIRST MOVE: Start both at dummy; move fast n+1 steps, then both to the end.
        # TRY: [1,2,3,4,5], n=2 -> [1,2,3,5]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### Remaining · Hour 6: Linked List Problem-Solving

### LC 203 — Remove Linked List Elements (Easy)

**LeetCode:** https://leetcode.com/problems/remove-linked-list-elements/

**Contract:** Remove all nodes whose value matches val; return possibly new head.

**Recognition:** “Delete matching linked nodes” implies dummy + skip current.next.

**Start here:** Inspect curr.next; bypass it if matching, advance only if kept.

**Algorithm:** At each predecessor, bypass matching successor; only advance if keeping successor.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,2,6,3,4,5,6], val=6 -> [1,2,3,4,5]

**Error trap:** Advancing pointer immediately after deletion (skips repeated matches).

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        # PATTERN: “Delete matching linked nodes” implies dummy + skip current.next.
        # FIRST MOVE: Inspect curr.next; bypass it if matching, advance only if kept.
        # TRY: [1,2,6,3,4,5,6], val=6 -> [1,2,3,4,5]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 83 — Remove Duplicates from Sorted List (Easy)

**LeetCode:** https://leetcode.com/problems/remove-duplicates-from-sorted-list/

**Contract:** Sorted linked list; retain exactly one copy per value.

**Recognition:** “Sorted, remove duplicates” -> adjacent comparison rather than hashing.

**Start here:** Walk curr and bypass next when values equal.

**Algorithm:** With sorted nodes, compare curr to curr.next; bypass duplicate, otherwise advance.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,1,2,3,3] -> [1,2,3]

**Error trap:** Advancing when a duplicate is skipped, leaving a third copy.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # PATTERN: “Sorted, remove duplicates” -> adjacent comparison rather than hashing.
        # FIRST MOVE: Walk curr and bypass next when values equal.
        # TRY: [1,1,2,3,3] -> [1,2,3]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```


### LC 25 — Reverse Nodes in k-Group (Hard)

**LeetCode:** https://leetcode.com/problems/reverse-nodes-in-k-group/

**Contract:** Reverse complete blocks of k nodes; leave any shorter trailing block unchanged.

**Recognition:** “Exactly k nodes; incomplete tail unchanged” -> find kth boundary before rewiring.

**Start here:** Find kth node, remember after block, reverse pointers until after, reconnect.

**Algorithm:** Locate kth node to confirm group exists; reverse until group successor; reconnect and repeat.

**Time / extra space:** O(n) time; O(1) space.

**Test to predict:** [1,2,3,4,5], k=2 -> [2,1,4,3,5]

**Error trap:** Reversing incomplete final group or losing its successor.

**Starter: reconstructed LeetCode-style Python3 scaffold (student fills the body):**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # TODO: write your algorithm here
        pass
```

**Guided blank scaffold:**

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # PATTERN: “Exactly k nodes; incomplete tail unchanged” -> find kth boundary before rewiring.
        # FIRST MOVE: Find kth node, remember after block, reverse pointers until after, reconnect.
        # TRY: [1,2,3,4,5], k=2 -> [2,1,4,3,5]
        # TODO: write and test each state update, then return/mutate as required.
        pass
```

## End of student workbook

Complete all required questions before remaining practice. Solutions are instructor-only; do not share the teacher companion.


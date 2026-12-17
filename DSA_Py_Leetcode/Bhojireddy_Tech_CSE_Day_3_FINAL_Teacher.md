# Bhojireddy Tech — CSE Day 3 FINAL — TEACHER (PRIVATE)

17 December 2026 | CSE-B • Part A | 6 classroom hours | Python 3 | Local teaching companion, not a LeetCode editor

> Day 3 follows the **page 2 CSE (Part A)** schedule. The Day 3 mandatory column contains 7 entries; Hours 5 and 6 are intentionally blank. All 28 distinct syllabus questions are included. These summaries are original classroom paraphrases; the live LeetCode page is the authoritative problem statement and Python signature. The prefilled contracts below are reconstructed, not verified verbatim.

## Teaching runbook

Use the student website on projector and teacher site privately. For each hour: 7 min concepts → 8 min select quick exercises → 35 min mandatory/problem attempts → 7 min explanation and retry → 3 min recap. Adjust the revision test hour for independent assessment. **Mandatory first within each hour; use additional exercises as time allows.**

Before writing code: (1) identify input and output type, (2) restate one test case, (3) read sortedness and constraints, (4) select a pattern, (5) state an invariant, (6) sketch edge cases, (7) fill the prefilled method, (8) Run then Submit on LeetCode.

## Shared foundations

- Python syntax: `for x in nums`, `enumerate(nums)`, `list.append`, `dict.get`, `set`, `sorted`, `heapq`, `collections.Counter`. Read LeetCode provided imports; insert needed imports if absent.

- Python list indexing is 0-based unless the problem explicitly requests 1-based positions (LC 167). `nums.sort()` mutates, while `sorted(nums)` returns a new list.

- For linked lists, `head` is a node reference, not a Python list. Save `next` before rewiring links. LeetCode provides ListNode; do not redefine it in submissions.

- For LC 278 the platform provides `isBadVersion`; for LC 703 the supplied class is **KthLargest**, not Solution. Exact live editor templates were inaccessible for verification.

- Pattern selection: 0/1/2 + in-place→three-way partition; kth/top k→heap; intervals→sort by start; two sorted arrays→merge pointers; sorted target sum→two pointers; monotone boolean boundary→binary search; sorted rows+columns→staircase. Distinguish LC 74 row-major global sorting from LC 240 row+column sorting.

- Complexity: explain O(n²) basic sorts, O(n log n) mergesort, O(n log k) heap selection, O(log n) binary search, O(m+n) staircase, O(1) auxiliary pointer space. Output memory and recursion stack should be named separately.

## Six-hour map

- H1 · Basic Sorting Algorithms — Mandatory: LC 75, LC 912; remaining: LC 147

- H2 · Divide and Conquer Sorting — Mandatory: LC 21; remaining: LC 88, LC 148, LC 315

- H3 · Quick Sort and Heap Sort — Mandatory: LC 703, LC 973; remaining: LC 215, LC 347

- H4 · Sorting-Based Problem Solving — Mandatory: LC 56, LC 350; remaining: LC 242, LC 349, LC 179, LC 451

- H5 · Searching and Sorting Combined — Mandatory: None designated in source; remaining: LC 167, LC 278, LC 74, LC 240, LC 4

- H6 · Full-Length DSA Revision Test — Mandatory: None designated in source; remaining: LC 217, LC 125, LC 206, LC 15, LC 11, LC 42

## H1 · Basic Sorting Algorithms (60 minutes)

**First principle:** Order elements; choose selection/insertion/bubble sort for explanation, then efficient sorting and Dutch-flag partition.

**Recognize the pattern:** Compare O(n²) basic sorting with O(n log n) comparison sorts. In-place vs extra memory matters.

**Board trace:** [3,1,2] → [1,2,3]

**Bridge activity:** Sort a three-colour input by moving low/mid/high pointers; try [2,0,2,1,1,0].

**Minute plan:** 0–7 concept; 7–15 quick exercises; 15–50 problem attempts; 50–57 review and retry; 57–60 recap. For H6, use 10-minute orientation, 40-minute timed independent test and 10-minute reflection.

### Hands-on short tasks — self-contained

#### H1 Q1 · Trace insertion

**Task:** Insert 2 into sorted prefix [1,4,5] while preserving order. Write the resulting list.

**Given → expected:** [1,4,5] + 2 → [1,2,4,5]

**Read fast:** Stop at first larger element.

**Teacher answer and cue:** [1,2,4,5]

#### H1 Q2 · Compare swaps

**Task:** Perform one full adjacent-pair bubble pass on [4,1,3,2]. Show the resulting array.

**Given → expected:** [4,1,3,2] → [1,3,2,4]

**Read fast:** Adjacent out-of-order swaps.

**Teacher answer and cue:** [1,3,2,4]

#### H1 Q3 · Selection step

**Task:** On [5,3,4,1], swap the minimum into index 0. What is the array?

**Given → expected:** [5,3,4,1] → [1,3,4,5]

**Read fast:** Find minimum index first.

**Teacher answer and cue:** [1,3,4,5]

#### H1 Q4 · Dutch flag trace

**Task:** For [2,0,1], start lo=mid=0, hi=2. Perform the first swap and state new hi and mid.

**Given → expected:** [2,0,1], first iteration → [1,0,2], hi=1,mid=0

**Read fast:** Swapped-in unknown value must be checked.

**Teacher answer and cue:** [1,0,2], hi=1, mid=0

#### H1 Q5 · Find the bug

**Task:** Given an in-place three-colour algorithm that increases mid after swapping a 2 rightward, explain the risk using [2,0,1].

**Given → expected:** [2,0,1] → wrong if mid skips new 1 at index 0

**Read fast:** Do not skip unknown swapped-in item.

**Teacher answer and cue:** Keep mid unchanged after a 2 swap; the value swapped in at mid is unclassified.

#### H1 Q6 · Complexity check

**Task:** A nested comparison sort performs comparisons for each pair. State worst-case growth and compare to merge sort.

**Given → expected:** n=1000 → O(n²) vs O(n log n)

**Read fast:** Count comparison pairs.

**Teacher answer and cue:** Quadratic O(n²); merge sort O(n log n).

### Mandatory LeetCode problems — cover before extras

#### LC 75 · Sort Colors — Mandatory · Medium

Open / Run / Submit: https://leetcode.com/problems/sort-colors/

**Question in plain English:** Reorder a list containing only 0, 1, and 2 in place; use constant extra space.

**Example:** nums=[2,0,2,1,1,0] → [0,0,1,1,2,2]

**Read fast / pattern:** Only 3 labels + in-place → Dutch national flag pointers.

**Algorithm before code:** Keep [0,lo) zeros, [lo,mid) ones, (hi,n) twos. At mid, swap 0 left, leave 1, swap 2 right without advancing mid.

**Trace:** Start [2,0,1]: swap 2 with last → [1,0,2]; skip 1; swap 0 left → [0,1,2].

**Edge case:** All identical labels; empty input; swapping a 2 must recheck the new mid.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What values are permitted? | 2. Maintain zero, one, unknown and two regions. | 3. For 2, swap with hi and DO NOT increment mid.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        lo = mid = 0
        hi = len(nums) - 1
        while mid <= hi:
            if nums[mid] == 0:
                nums[lo], nums[mid] = nums[mid], nums[lo]
                lo += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[hi] = nums[hi], nums[mid]
                hi -= 1
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def sortColors(self, nums: List[int]) -> None:` — Explain control flow or return format before moving on.

`lo = mid = 0` — Explain which state or pointer this line updates and why the invariant remains true.

`hi = len(nums) - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while mid <= hi:` — Explain which state or pointer this line updates and why the invariant remains true.

`if nums[mid] == 0:` — Explain which state or pointer this line updates and why the invariant remains true.

`nums[lo], nums[mid] = nums[mid], nums[lo]` — Explain which state or pointer this line updates and why the invariant remains true.

`lo += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`mid += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`elif nums[mid] == 1:` — Explain which state or pointer this line updates and why the invariant remains true.

`mid += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`nums[mid], nums[hi] = nums[hi], nums[mid]` — Explain which state or pointer this line updates and why the invariant remains true.

`hi -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Each case expands one correctly classified region; the unknown interval shrinks each iteration.

**Time / space:** O(n); O(1) auxiliary.

**Common mistake:** Incrementing mid after swapping a 2 skips an unchecked value.

**Follow-up:** Change the sample to trigger the edge case: All identical labels; empty input; swapping a 2 must recheck the new mid.

#### LC 912 · Sort an Array — Mandatory · Medium

Open / Run / Submit: https://leetcode.com/problems/sort-an-array/

**Question in plain English:** Return the integers in ascending order; duplicates and negatives are allowed.

**Example:** [5,2,3,1] → [1,2,3,5]

**Read fast / pattern:** General-purpose sorting with predictable worst case → merge sort.

**Algorithm before code:** Recursively split halves; merge by choosing smaller front. Return a new sorted list.

**Trace:** [5,2]→[2,5], [3,1]→[1,3], merge→[1,2,3,5].

**Edge case:** Empty and negative numbers; do not use O(n²) insertion sort for large n.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. How does sorting two halves help? | 2. Use two indices to merge sorted halves. | 3. Recursively merge until one ordered list remains.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_sort(a):
            if len(a) <= 1:
                return a
            m = len(a) // 2
            left = merge_sort(a[:m]); right = merge_sort(a[m:])
            i = j = 0
            out = []
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    out.append(left[i]); i += 1
                else:
                    out.append(right[j]); j += 1
            return out + left[i:] + right[j:]
        return merge_sort(nums)
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def sortArray(self, nums: List[int]) -> List[int]:` — Explain control flow or return format before moving on.

`def merge_sort(a):` — Explain control flow or return format before moving on.

`if len(a) <= 1:` — Explain which state or pointer this line updates and why the invariant remains true.

`return a` — Explain control flow or return format before moving on.

`m = len(a) // 2` — Explain which state or pointer this line updates and why the invariant remains true.

`left = merge_sort(a[:m]); right = merge_sort(a[m:])` — Explain which state or pointer this line updates and why the invariant remains true.

`i = j = 0` — Explain which state or pointer this line updates and why the invariant remains true.

`out = []` — Explain which state or pointer this line updates and why the invariant remains true.

`while i < len(left) and j < len(right):` — Explain control flow or return format before moving on.

`if left[i] <= right[j]:` — Explain which state or pointer this line updates and why the invariant remains true.

`out.append(left[i]); i += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`out.append(right[j]); j += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return out + left[i:] + right[j:]` — Explain control flow or return format before moving on.

`return merge_sort(nums)` — Explain control flow or return format before moving on.

**Correctness:** Each recursive half is sorted by induction; linear merge preserves order of the next smallest element.

**Time / space:** O(n log n); O(n) auxiliary, including slices and merge buffers.

**Common mistake:** Do not assume Python list.sort() explains the requested sorting algorithm.

**Follow-up:** Change the sample to trigger the edge case: Empty and negative numbers; do not use O(n²) insertion sort for large n.

### Additional competitive / medium–advanced problems

#### LC 147 · Insertion Sort List — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/insertion-sort-list/

**Question in plain English:** Sort a singly linked list in ascending order by inserting each original node into its proper position.

**Example:** 4→2→1→3 → 1→2→3→4

**Read fast / pattern:** Linked list + insertion → dummy head and pointer relinking.

**Algorithm before code:** Detach each node from input; scan sorted prefix for first greater element; splice node there.

**Trace:** Insert 4, then 2 before 4, then 1 before 2, then 3 before 4.

**Edge case:** Single node; equal values; save the next original node before insertion.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. How do you insert into a sorted linked list? | 2. Use dummy as the head of sorted output. | 3. Save cur.next before relinking cur.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        cur = head
        while cur:
            nxt = cur.next
            p = dummy
            while p.next and p.next.val <= cur.val:
                p = p.next
            cur.next = p.next
            p.next = cur
            cur = nxt
        return dummy.next
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:` — Explain control flow or return format before moving on.

`dummy = ListNode(0)` — Explain which state or pointer this line updates and why the invariant remains true.

`cur = head` — Explain which state or pointer this line updates and why the invariant remains true.

`while cur:` — Explain control flow or return format before moving on.

`nxt = cur.next` — Explain which state or pointer this line updates and why the invariant remains true.

`p = dummy` — Explain which state or pointer this line updates and why the invariant remains true.

`while p.next and p.next.val <= cur.val:` — Explain which state or pointer this line updates and why the invariant remains true.

`p = p.next` — Explain which state or pointer this line updates and why the invariant remains true.

`cur.next = p.next` — Explain which state or pointer this line updates and why the invariant remains true.

`p.next = cur` — Explain which state or pointer this line updates and why the invariant remains true.

`cur = nxt` — Explain which state or pointer this line updates and why the invariant remains true.

`return dummy.next` — Explain control flow or return format before moving on.

**Correctness:** The prefix after each insertion is sorted; inserting at the first later value keeps it sorted.

**Time / space:** O(n²) worst case; O(1) auxiliary.

**Common mistake:** Overwriting cur.next before remembering nxt loses the input remainder.

**Follow-up:** Change the sample to trigger the edge case: Single node; equal values; save the next original node before insertion.

**Hour recap:** Count comparison pairs. Ask: what input property made this approach legal? What is the loop invariant?

## H2 · Divide and Conquer Sorting (60 minutes)

**First principle:** Split, solve each half, merge ordered results; merge two sorted linked lists by pointer rewiring.

**Recognize the pattern:** A merge step is linear; log₂ n split levels give O(n log n).

**Board trace:** Merge [1,3,5] and [2,4] → [1,2,3,4,5]

**Bridge activity:** Trace left/right pointers on [1,4] and [2,3]; identify which advances.

**Minute plan:** 0–7 concept; 7–15 quick exercises; 15–50 problem attempts; 50–57 review and retry; 57–60 recap. For H6, use 10-minute orientation, 40-minute timed independent test and 10-minute reflection.

### Hands-on short tasks — self-contained

#### H2 Q1 · Merge pointers

**Task:** Merge [1,4,9] and [2,3,8]; write the first four values emitted.

**Given → expected:** [1,4,9],[2,3,8] → [1,2,3,4]

**Read fast:** Take smaller current head.

**Teacher answer and cue:** [1,2,3,4]

#### H2 Q2 · Boundary case

**Task:** Merge [] with [2,5]. What is output and which pointer is already exhausted?

**Given → expected:** [],[2,5] → [2,5]

**Read fast:** Append remaining list.

**Teacher answer and cue:** [2,5]; left is exhausted immediately.

#### H2 Q3 · Tail write

**Task:** nums1=[1,3,0,0], m=2; nums2=[2,4],n=2. Which value goes to final index 3 first?

**Given → expected:** [1,3,0,0] and [2,4] → final index=4

**Read fast:** Compare 3 vs 4.

**Teacher answer and cue:** 4 is written at index 3.

#### H2 Q4 · Split list

**Task:** Split 4→1→3→2 into two length-2 lists and state the next links after cutting.

**Given → expected:** 4→1→3→2 → 4→1 | 3→2

**Read fast:** Slow/fast, sever midpoint link.

**Teacher answer and cue:** 4→1→None, 3→2→None

#### H2 Q5 · Count right side

**Task:** For [3,1,2], write how many strictly smaller values are to the right of each element.

**Given → expected:** [3,1,2] → [2,0,0]

**Read fast:** Right-to-left counts.

**Teacher answer and cue:** [2,0,0]

#### H2 Q6 · Merge cost

**Task:** For 8 elements, each merge level visits all 8 elements. How many split/merge levels and total work order?

**Given → expected:** 8 elements → 3 levels, ~24 merges

**Read fast:** log₂ 8 = 3.

**Teacher answer and cue:** 3 merge levels; Θ(n log n) work overall.

### Mandatory LeetCode problems — cover before extras

#### LC 21 · Merge Two Sorted Lists — Mandatory · Easy

Open / Run / Submit: https://leetcode.com/problems/merge-two-sorted-lists/

**Question in plain English:** Merge two nondecreasing linked lists into one sorted linked list by reusing their nodes.

**Example:** 1→2→4 and 1→3→4 → 1→1→2→3→4→4

**Read fast / pattern:** Already sorted linked lists → merge pointers and dummy.

**Algorithm before code:** Compare current nodes; append smaller node, advance that list; attach remainder.

**Trace:** Take 1 from first, 1 from second, then 2 then 3 then 4 then 4.

**Edge case:** One or both lists empty; duplicate values.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Which of two heads is next smallest? | 2. Use a dummy and a tail pointer. | 3. Attach the nonempty remainder when one list ends.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:` — Explain control flow or return format before moving on.

`dummy = ListNode(0)` — Explain which state or pointer this line updates and why the invariant remains true.

`tail = dummy` — Explain which state or pointer this line updates and why the invariant remains true.

`while list1 and list2:` — Explain control flow or return format before moving on.

`if list1.val <= list2.val:` — Explain which state or pointer this line updates and why the invariant remains true.

`tail.next = list1` — Explain which state or pointer this line updates and why the invariant remains true.

`list1 = list1.next` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`tail.next = list2` — Explain which state or pointer this line updates and why the invariant remains true.

`list2 = list2.next` — Explain which state or pointer this line updates and why the invariant remains true.

`tail = tail.next` — Explain which state or pointer this line updates and why the invariant remains true.

`tail.next = list1 if list1 else list2` — Explain which state or pointer this line updates and why the invariant remains true.

`return dummy.next` — Explain control flow or return format before moving on.

**Correctness:** Every selected head is the smallest unmerged value; the remainder of the other list is already ordered.

**Time / space:** O(m+n); O(1) auxiliary.

**Common mistake:** Returning dummy instead of dummy.next adds an unwanted node.

**Follow-up:** Change the sample to trigger the edge case: One or both lists empty; duplicate values.

### Additional competitive / medium–advanced problems

#### LC 88 · Merge Sorted Array — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/merge-sorted-array/

**Question in plain English:** Merge nums2 into the end of nums1, whose last n positions are reserved; modify nums1 in place.

**Example:** nums1=[1,2,3,0,0,0],m=3; nums2=[2,5,6],n=3 → [1,2,2,3,5,6]

**Read fast / pattern:** Sorted arrays + spare tail → fill from the back.

**Algorithm before code:** Compare nums1[m-1] and nums2[n-1], place larger at final writable index; finish remaining nums2.

**Trace:** Write 6 at index 5, 5 at 4, 3 at 3, 2 at 2, 2 at 1.

**Edge case:** m=0; n=0; 0 can be a valid actual element.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Where is unused space? | 2. Compare from right to left. | 3. Stop when all nums2 elements are placed.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i, j, write = m - 1, n - 1, m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[write] = nums1[i]
                i -= 1
            else:
                nums1[write] = nums2[j]
                j -= 1
            write -= 1
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:` — Explain control flow or return format before moving on.

`i, j, write = m - 1, n - 1, m + n - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while j >= 0:` — Explain which state or pointer this line updates and why the invariant remains true.

`if i >= 0 and nums1[i] > nums2[j]:` — Explain which state or pointer this line updates and why the invariant remains true.

`nums1[write] = nums1[i]` — Explain which state or pointer this line updates and why the invariant remains true.

`i -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`nums1[write] = nums2[j]` — Explain which state or pointer this line updates and why the invariant remains true.

`j -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`write -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Writing the largest unplaced value to the rightmost slot cannot overwrite needed smaller elements.

**Time / space:** O(m+n); O(1) auxiliary.

**Common mistake:** Starting at index 0 overwrites unprocessed nums1 values.

**Follow-up:** Change the sample to trigger the edge case: m=0; n=0; 0 can be a valid actual element.

#### LC 148 · Sort List — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/sort-list/

**Question in plain English:** Sort a singly linked list ascending using merge sort on linked nodes.

**Example:** 4→2→1→3 → 1→2→3→4

**Read fast / pattern:** Linked list + O(n log n) sorting → split with fast/slow, merge recursively.

**Algorithm before code:** Find midpoint with fast/slow, cut list, recursively sort two halves, merge sorted results.

**Trace:** Split 4→2 and 1→3; sort to 2→4,1→3; merge to 1→2→3→4.

**Edge case:** Cut the list or recursion never shrinks; one-node base case.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. How do you split a list in half? | 2. Cut at slow.next before recursing. | 3. Reuse standard sorted linked-list merge.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        right = slow.next
        slow.next = None
        left = self.sortList(head)
        right = self.sortList(right)
        dummy = ListNode(0)
        tail = dummy
        while left and right:
            if left.val <= right.val:
                tail.next, left = left, left.next
            else:
                tail.next, right = right, right.next
            tail = tail.next
        tail.next = left or right
        return dummy.next
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:` — Explain control flow or return format before moving on.

`if not head or not head.next:` — Explain control flow or return format before moving on.

`return head` — Explain control flow or return format before moving on.

`slow, fast = head, head.next` — Explain which state or pointer this line updates and why the invariant remains true.

`while fast and fast.next:` — Explain control flow or return format before moving on.

`slow = slow.next` — Explain which state or pointer this line updates and why the invariant remains true.

`fast = fast.next.next` — Explain which state or pointer this line updates and why the invariant remains true.

`right = slow.next` — Explain which state or pointer this line updates and why the invariant remains true.

`slow.next = None` — Explain which state or pointer this line updates and why the invariant remains true.

`left = self.sortList(head)` — Explain which state or pointer this line updates and why the invariant remains true.

`right = self.sortList(right)` — Explain which state or pointer this line updates and why the invariant remains true.

`dummy = ListNode(0)` — Explain which state or pointer this line updates and why the invariant remains true.

`tail = dummy` — Explain which state or pointer this line updates and why the invariant remains true.

`while left and right:` — Explain control flow or return format before moving on.

`if left.val <= right.val:` — Explain which state or pointer this line updates and why the invariant remains true.

`tail.next, left = left, left.next` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`tail.next, right = right, right.next` — Explain which state or pointer this line updates and why the invariant remains true.

`tail = tail.next` — Explain which state or pointer this line updates and why the invariant remains true.

`tail.next = left or right` — Explain which state or pointer this line updates and why the invariant remains true.

`return dummy.next` — Explain control flow or return format before moving on.

**Correctness:** Each split yields smaller sublists; recursive sorted halves are merged in order.

**Time / space:** O(n log n); O(log n) recursion auxiliary (node rearrangement in place).

**Common mistake:** Forgetting slow.next=None creates infinite recursion.

**Follow-up:** Change the sample to trigger the edge case: Cut the list or recursion never shrinks; one-node base case.

#### LC 315 · Count of Smaller Numbers After Self — Additional · Hard

Open / Run / Submit: https://leetcode.com/problems/count-of-smaller-numbers-after-self/

**Question in plain English:** For each position, count values strictly smaller that occur to its right.

**Example:** [5,2,6,1] → [2,1,1,0]

**Read fast / pattern:** Right-side counts + arbitrary values → coordinate compression and Fenwick tree.

**Algorithm before code:** Compress distinct values to ranks; scan right to left; query count of ranks < current, then insert current.

**Trace:** Right to left: 1→0, 6→1, 2→1, 5→2.

**Edge case:** Duplicates must not count as smaller; negative values need compression.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Why scan from right to left? | 2. Compress values to 1-based ranks. | 3. Query prefix rank-1 then update rank.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        rank = {v:i+1 for i,v in enumerate(sorted(set(nums)))}
        bit = [0] * (len(rank) + 1)
        def add(i):
            while i < len(bit):
                bit[i] += 1
                i += i & -i
        def query(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s
        ans = []
        for x in reversed(nums):
            r = rank[x]
            ans.append(query(r - 1))
            add(r)
        return ans[::-1]
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def countSmaller(self, nums: List[int]) -> List[int]:` — Explain control flow or return format before moving on.

`rank = {v:i+1 for i,v in enumerate(sorted(set(nums)))}` — Explain which state or pointer this line updates and why the invariant remains true.

`bit = [0] * (len(rank) + 1)` — Explain which state or pointer this line updates and why the invariant remains true.

`def add(i):` — Explain control flow or return format before moving on.

`while i < len(bit):` — Explain control flow or return format before moving on.

`bit[i] += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`i += i & -i` — Explain which state or pointer this line updates and why the invariant remains true.

`def query(i):` — Explain control flow or return format before moving on.

`s = 0` — Explain which state or pointer this line updates and why the invariant remains true.

`while i > 0:` — Explain control flow or return format before moving on.

`s += bit[i]` — Explain which state or pointer this line updates and why the invariant remains true.

`i -= i & -i` — Explain which state or pointer this line updates and why the invariant remains true.

`return s` — Explain control flow or return format before moving on.

`ans = []` — Explain which state or pointer this line updates and why the invariant remains true.

`for x in reversed(nums):` — Explain control flow or return format before moving on.

`r = rank[x]` — Explain which state or pointer this line updates and why the invariant remains true.

`ans.append(query(r - 1))` — Explain control flow or return format before moving on.

`add(r)` — Explain control flow or return format before moving on.

`return ans[::-1]` — Explain control flow or return format before moving on.

**Correctness:** Fenwick prefix sums represent values already visited on the right; querying rank−1 counts exactly strictly smaller values.

**Time / space:** O(n log n); O(n) auxiliary.

**Common mistake:** Querying rank rather than rank−1 counts equals incorrectly.

**Follow-up:** Change the sample to trigger the edge case: Duplicates must not count as smaller; negative values need compression.

**Hour recap:** log₂ 8 = 3. Ask: what input property made this approach legal? What is the loop invariant?

## H3 · Quick Sort and Heap Sort (60 minutes)

**First principle:** Quickselect partitions around a pivot; a min-heap of size k tracks largest k values.

**Recognize the pattern:** “kth”/“top k” usually needs a heap or partition, not a complete sort.

**Board trace:** For [3,2,1,5,6,4], k=2 → 5

**Bridge activity:** Trace heap capacity 2 when numbers 5,1,4 arrive.

**Minute plan:** 0–7 concept; 7–15 quick exercises; 15–50 problem attempts; 50–57 review and retry; 57–60 recap. For H6, use 10-minute orientation, 40-minute timed independent test and 10-minute reflection.

### Hands-on short tasks — self-contained

#### H3 Q1 · Heap retention

**Task:** Maintain two largest values after stream [5,1,4]. Give the min-heap contents as a set and root.

**Given → expected:** k=2,[5,1,4] → {4,5}, root 4

**Read fast:** Pop smallest when size > k.

**Teacher answer and cue:** {4,5}, minimum 4

#### H3 Q2 · Distance key

**Task:** Compare [3,4] and [1,6] by squared Euclidean distance. Which is closer?

**Given → expected:** 25 vs 37 → [3,4] closer

**Read fast:** No square root required.

**Teacher answer and cue:** [3,4] because 9+16=25 < 1+36=37.

#### H3 Q3 · Rank duplicates

**Task:** What is kth largest for [4,4,1], k=2?

**Given → expected:** [4,4,1],k=2 → 4

**Read fast:** Do not deduplicate.

**Teacher answer and cue:** 4

#### H3 Q4 · Frequency ranking

**Task:** From [2,2,3,3,3,4], return the single most frequent value.

**Given → expected:** k=1 → [3]

**Read fast:** Count first, select key.

**Teacher answer and cue:** 3

#### H3 Q5 · Partition idea

**Task:** With pivot 3, partition values [5,1,3,2] into less-than, equal, greater groups.

**Given → expected:** [5,1,3,2] → [1,2] | [3] | [5]

**Read fast:** Relative order need not be preserved.

**Teacher answer and cue:** [1,2] | [3] | [5]

#### H3 Q6 · Heap vs full sort

**Task:** If n=10000 and k=3, compare typical heap-selection growth to full comparison sort growth.

**Given → expected:** n=10000,k=3 → O(n log k) vs O(n log n)

**Read fast:** Bound heap to size k.

**Teacher answer and cue:** Heap selection O(n log k) versus full sort O(n log n).

### Mandatory LeetCode problems — cover before extras

#### LC 703 · Kth Largest Element in a Stream — Mandatory · Easy

Open / Run / Submit: https://leetcode.com/problems/kth-largest-element-in-a-stream/

**Question in plain English:** Create an object with k and initial numbers; each add(val) returns the kth largest among all seen numbers.

**Example:** k=3, nums=[4,5,8,2]; add(3)→4, add(5)→5

**Read fast / pattern:** Streaming kth largest → bounded min-heap size k.

**Algorithm before code:** Keep exactly the k largest seen values in a min-heap; root is kth largest.

**Trace:** With k=3: [4,5,8] root 4; adding 3 leaves root 4; adding 5 gives root 5.

**Edge case:** Initial list may have fewer than k values; API needs __init__ and add (not class Solution).

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        # TODO: initialize heap and k
        pass

    def add(self, val: int) -> int:
        # TODO: insert and return kth largest
        pass
```

**Hints:** 1. Which k values must be retained? | 2. Keep min-heap of size k. | 3. Return the smallest of the retained k values.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        import heapq
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
```

**Line-by-line instructor walkthrough:**

`class KthLargest:` — Explain control flow or return format before moving on.

`def __init__(self, k: int, nums: List[int]):` — Explain control flow or return format before moving on.

`self.k = k` — Explain which state or pointer this line updates and why the invariant remains true.

`self.heap = []` — Explain which state or pointer this line updates and why the invariant remains true.

`for x in nums:` — Explain control flow or return format before moving on.

`self.add(x)` — Explain control flow or return format before moving on.

`def add(self, val: int) -> int:` — Explain control flow or return format before moving on.

`import heapq` — Explain control flow or return format before moving on.

`heapq.heappush(self.heap, val)` — Explain control flow or return format before moving on.

`if len(self.heap) > self.k:` — Explain control flow or return format before moving on.

`heapq.heappop(self.heap)` — Explain control flow or return format before moving on.

`return self.heap[0]` — Explain control flow or return format before moving on.

**Correctness:** After each insertion, removing the smallest when over capacity retains the k largest; their minimum is kth largest.

**Time / space:** Construction O(n log k); add O(log k); O(k) auxiliary.

**Common mistake:** A max-heap root would be the largest, not the kth largest.

**Follow-up:** Change the sample to trigger the edge case: Initial list may have fewer than k values; API needs __init__ and add (not class Solution).

#### LC 973 · K Closest Points to Origin — Mandatory · Medium

Open / Run / Submit: https://leetcode.com/problems/k-closest-points-to-origin/

**Question in plain English:** Return any k points with smallest squared distance to (0,0); ordering of returned points is irrelevant.

**Example:** points=[[1,3],[-2,2]],k=1 → [[-2,2]]

**Read fast / pattern:** k closest → distance key and selection/heap.

**Algorithm before code:** Compute x²+y² (no square root); use heapq.nsmallest(k, points, key=...).

**Trace:** [1,3] has 10; [-2,2] has 8; choose [-2,2].

**Edge case:** Ties may allow multiple valid outputs; no sqrt needed.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What is the distance metric? | 2. Compare squared distances. | 3. A size-k selection heap avoids sorting every point.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import heapq
        return heapq.nsmallest(k, points, key=lambda p: p[0]*p[0]+p[1]*p[1])
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:` — Explain control flow or return format before moving on.

`import heapq` — Explain control flow or return format before moving on.

`return heapq.nsmallest(k, points, key=lambda p: p[0]*p[0]+p[1]*p[1])` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Ordering by squared Euclidean distance is identical to ordering by actual distance.

**Time / space:** O(n log k) for k<n (heap selection); O(k) auxiliary, excluding output.

**Common mistake:** Sorting by x or x+y does not measure Euclidean distance.

**Follow-up:** Change the sample to trigger the edge case: Ties may allow multiple valid outputs; no sqrt needed.

### Additional competitive / medium–advanced problems

#### LC 215 · Kth Largest Element in an Array — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/kth-largest-element-in-an-array/

**Question in plain English:** Find kth largest (counting duplicates) in an unsorted integer list.

**Example:** [3,2,1,5,6,4], k=2 → 5

**Read fast / pattern:** Kth order statistic → min-heap or quickselect.

**Algorithm before code:** Keep a size-k min-heap; each new value enters, remove smallest when needed; root is answer.

**Trace:** Keep largest 2 from [3,2,1,5,6,4] → [5,6]; root 5.

**Edge case:** Duplicates count separately; k is 1-based.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Do duplicates count? | 2. Retain k largest, not k distinct values. | 3. A bounded min-heap root is the answer.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq
        heap = []
        for x in nums:
            heapq.heappush(heap, x)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def findKthLargest(self, nums: List[int], k: int) -> int:` — Explain control flow or return format before moving on.

`import heapq` — Explain control flow or return format before moving on.

`heap = []` — Explain which state or pointer this line updates and why the invariant remains true.

`for x in nums:` — Explain control flow or return format before moving on.

`heapq.heappush(heap, x)` — Explain control flow or return format before moving on.

`if len(heap) > k:` — Explain control flow or return format before moving on.

`heapq.heappop(heap)` — Explain control flow or return format before moving on.

`return heap[0]` — Explain control flow or return format before moving on.

**Correctness:** The heap retains exactly the largest k processed values; its minimum is the kth largest.

**Time / space:** O(n log k); O(k) auxiliary.

**Common mistake:** Using a set changes duplicate rankings.

**Follow-up:** Change the sample to trigger the edge case: Duplicates count separately; k is 1-based.

#### LC 347 · Top K Frequent Elements — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/top-k-frequent-elements/

**Question in plain English:** Return the k distinct values occurring most often in nums; output order is arbitrary.

**Example:** [1,1,1,2,2,3], k=2 → [1,2]

**Read fast / pattern:** Top k by count → frequency map + heap.

**Algorithm before code:** Count with Counter; select k keys by count using heapq.nlargest.

**Trace:** Counts 1:3, 2:2, 3:1; keep 1 and 2.

**Edge case:** Do not return duplicates; tie order can vary.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What should be ranked: positions or distinct values? | 2. Count each number in a dictionary. | 3. Select k dictionary keys by count.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        import heapq
        freq = Counter(nums)
        return heapq.nlargest(k, freq, key=freq.get)
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def topKFrequent(self, nums: List[int], k: int) -> List[int]:` — Explain control flow or return format before moving on.

`from collections import Counter` — Explain control flow or return format before moving on.

`import heapq` — Explain control flow or return format before moving on.

`freq = Counter(nums)` — Explain which state or pointer this line updates and why the invariant remains true.

`return heapq.nlargest(k, freq, key=freq.get)` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Frequency map has exact occurrence counts; selection returns keys with the k highest counts.

**Time / space:** O(n + u log k), u distinct values; O(u+k) auxiliary.

**Common mistake:** Do not use sorted(nums) as a substitute for frequency counting.

**Follow-up:** Change the sample to trigger the edge case: Do not return duplicates; tie order can vary.

**Hour recap:** Bound heap to size k. Ask: what input property made this approach legal? What is the loop invariant?

## H4 · Sorting-Based Problem Solving (60 minutes)

**First principle:** Sort to make neighbors or interval order meaningful; frequency maps count without sorting.

**Recognize the pattern:** Sort intervals by start; count words/values with dictionaries when ordering alone is insufficient.

**Board trace:** Merge [1,3],[2,6],[8,10] → [1,6],[8,10]

**Bridge activity:** Explain why adjacent sorted intervals are sufficient to merge.

**Minute plan:** 0–7 concept; 7–15 quick exercises; 15–50 problem attempts; 50–57 review and retry; 57–60 recap. For H6, use 10-minute orientation, 40-minute timed independent test and 10-minute reflection.

### Hands-on short tasks — self-contained

#### H4 Q1 · Interval merge

**Task:** Merge intervals [[2,4],[1,3],[7,8]]. Output ordered merged ranges.

**Given → expected:** [[2,4],[1,3],[7,8]] → [[1,4],[7,8]]

**Read fast:** Sort by start first.

**Teacher answer and cue:** [[1,4],[7,8]]

#### H4 Q2 · Touching endpoints

**Task:** Do closed intervals [1,4] and [4,7] overlap? Write the merge result.

**Given → expected:** [1,4],[4,7] → [1,7]

**Read fast:** Overlap test next.start<=last.end.

**Teacher answer and cue:** Yes; [1,7].

#### H4 Q3 · Unique intersection

**Task:** Compute the distinct common values of [1,1,2,3] and [1,2,2].

**Given → expected:** → [1,2] in any order

**Read fast:** Set intersection.

**Teacher answer and cue:** [1,2]

#### H4 Q4 · Multiset intersection

**Task:** Compute intersection with counts for [1,1,2,3] and [1,2,2].

**Given → expected:** → [1,2] in any order

**Read fast:** Count min frequencies.

**Teacher answer and cue:** [1,2]

#### H4 Q5 · Anagram counter

**Task:** Do "aabb" and "abab" have identical character frequencies? Give the counts.

**Given → expected:** aabb/abab → True; a:2,b:2

**Read fast:** Order ignored, count retained.

**Teacher answer and cue:** Yes; Counter(a=2,b=2) for both.

#### H4 Q6 · Concatenation comparison

**Task:** Which ordering yields larger string for a="3" and b="30": a+b or b+a?

**Given → expected:** "330" vs "303" → "330"

**Read fast:** Compare joined strings.

**Teacher answer and cue:** a before b because "330" > "303".

### Mandatory LeetCode problems — cover before extras

#### LC 56 · Merge Intervals — Mandatory · Medium

Open / Run / Submit: https://leetcode.com/problems/merge-intervals/

**Question in plain English:** Merge overlapping closed intervals and return non-overlapping intervals sorted by start.

**Example:** [[1,3],[2,6],[8,10],[15,18]] → [[1,6],[8,10],[15,18]]

**Read fast / pattern:** Overlapping ranges → sort by start, merge with last result.

**Algorithm before code:** Sort intervals by start; if next.start<=last.end extend last.end; otherwise append.

**Trace:** [1,3] and [2,6] overlap → [1,6]; [8,10] starts new interval.

**Edge case:** Touching [1,4],[4,5] merge; input order is arbitrary.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What order makes overlaps local? | 2. Sort by start coordinate. | 3. When start<=last.end, extend the end using max.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        out = []
        for a, b in intervals:
            if out and a <= out[-1][1]:
                out[-1][1] = max(out[-1][1], b)
            else:
                out.append([a, b])
        return out
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def merge(self, intervals: List[List[int]]) -> List[List[int]]:` — Explain control flow or return format before moving on.

`intervals.sort(key=lambda x: x[0])` — Explain which state or pointer this line updates and why the invariant remains true.

`out = []` — Explain which state or pointer this line updates and why the invariant remains true.

`for a, b in intervals:` — Explain control flow or return format before moving on.

`if out and a <= out[-1][1]:` — Explain which state or pointer this line updates and why the invariant remains true.

`out[-1][1] = max(out[-1][1], b)` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`out.append([a, b])` — Explain control flow or return format before moving on.

`return out` — Explain control flow or return format before moving on.

**Correctness:** Once starts are sorted, only the latest merged interval can overlap the next interval.

**Time / space:** O(n log n); O(n) output, O(log n) to O(n) sort stack depending implementation.

**Common mistake:** Forgetting max end shrinks containing intervals.

**Follow-up:** Change the sample to trigger the edge case: Touching [1,4],[4,5] merge; input order is arbitrary.

#### LC 350 · Intersection of Two Arrays II — Mandatory · Easy

Open / Run / Submit: https://leetcode.com/problems/intersection-of-two-arrays-ii/

**Question in plain English:** Return each value appearing in both arrays as many times as it appears in both (minimum multiplicity).

**Example:** [1,2,2,1] and [2,2] → [2,2]

**Read fast / pattern:** Duplicates matter → frequency counts, not a set.

**Algorithm before code:** Count nums1; for each x in nums2, emit it if count positive and decrement.

**Trace:** Counter[2]=2; two 2s from nums2 produce [2,2].

**Edge case:** Empty arrays; a set would discard multiplicity.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Is [2,2] supposed to keep both copies? | 2. Count frequencies. | 3. Decrease frequency after appending.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        from collections import Counter
        freq = Counter(nums1)
        out = []
        for x in nums2:
            if freq[x] > 0:
                out.append(x)
                freq[x] -= 1
        return out
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:` — Explain control flow or return format before moving on.

`from collections import Counter` — Explain control flow or return format before moving on.

`freq = Counter(nums1)` — Explain which state or pointer this line updates and why the invariant remains true.

`out = []` — Explain which state or pointer this line updates and why the invariant remains true.

`for x in nums2:` — Explain control flow or return format before moving on.

`if freq[x] > 0:` — Explain control flow or return format before moving on.

`out.append(x)` — Explain control flow or return format before moving on.

`freq[x] -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return out` — Explain control flow or return format before moving on.

**Correctness:** Every emitted occurrence consumes one occurrence from each array; hence exactly the minimum count is returned.

**Time / space:** O(n+m); O(n) auxiliary for counts, O(min(n,m)) output.

**Common mistake:** Using a set loses repeated values.

**Follow-up:** Change the sample to trigger the edge case: Empty arrays; a set would discard multiplicity.

### Additional competitive / medium–advanced problems

#### LC 242 · Valid Anagram — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/valid-anagram/

**Question in plain English:** Decide whether two strings contain the same letters with the same multiplicities.

**Example:** s="anagram",t="nagaram" → True

**Read fast / pattern:** Same character multiset → equal frequency maps.

**Algorithm before code:** Count each character in s and t and compare counts.

**Trace:** a:3,n:1,g:1,r:1,m:1 matches after reordering.

**Edge case:** Equal length not enough; case and Unicode depend on problem constraints.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Does order matter? | 2. What matters besides set membership? | 3. Compare frequency counters.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        return Counter(s) == Counter(t)
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def isAnagram(self, s: str, t: str) -> bool:` — Explain control flow or return format before moving on.

`from collections import Counter` — Explain control flow or return format before moving on.

`return Counter(s) == Counter(t)` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Two strings are permutations precisely when each character appears equally often.

**Time / space:** O(n+m); O(u) for distinct characters.

**Common mistake:** Checking only unique sets misses repeated counts.

**Follow-up:** Change the sample to trigger the edge case: Equal length not enough; case and Unicode depend on problem constraints.

#### LC 349 · Intersection of Two Arrays — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/intersection-of-two-arrays/

**Question in plain English:** Return each common distinct number once; order is arbitrary.

**Example:** [1,2,2,1] and [2,2] → [2]

**Read fast / pattern:** Only unique common values → set intersection.

**Algorithm before code:** Convert both lists to sets; return list of their intersection.

**Trace:** {1,2} ∩ {2}={2}.

**Edge case:** Order irrelevant; contrast LC 350 multiplicities.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Must duplicates be preserved? | 2. Use a set for unique membership. | 3. Return set intersection as a list.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return list(set(nums1) & set(nums2))
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:` — Explain control flow or return format before moving on.

`return list(set(nums1) & set(nums2))` — Explain control flow or return format before moving on.

**Correctness:** Set membership is unique; their intersection contains every distinct shared value once.

**Time / space:** O(n+m) expected; O(n+m) auxiliary.

**Common mistake:** Keeping duplicates would violate this question (unlike LC 350).

**Follow-up:** Change the sample to trigger the edge case: Order irrelevant; contrast LC 350 multiplicities.

#### LC 179 · Largest Number — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/largest-number/

**Question in plain English:** Reorder nonnegative integers so concatenating them produces the lexicographically largest possible numeric string.

**Example:** [3,30,34,5,9] → "9534330"

**Read fast / pattern:** Custom ordering of numeric strings → compare a+b vs b+a.

**Algorithm before code:** Convert to strings, sort with comparator selecting a before b when a+b>b+a, join; normalize all-zeros to "0".

**Trace:** "9" before "34" since "934" > "349".

**Edge case:** [0,0] should output "0"; ordinary numeric descending sort fails.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Which is better: 3 then 30, or 30 then 3? | 2. Compare a+b with b+a as strings. | 3. Normalize leading zeros in all-zero result.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        from functools import cmp_to_key
        parts = list(map(str, nums))
        def cmp(a, b):
            if a+b > b+a: return -1
            if a+b < b+a: return 1
            return 0
        parts.sort(key=cmp_to_key(cmp))
        out = ''.join(parts)
        return '0' if out[0] == '0' else out
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def largestNumber(self, nums: List[int]) -> str:` — Explain control flow or return format before moving on.

`from functools import cmp_to_key` — Explain control flow or return format before moving on.

`parts = list(map(str, nums))` — Explain which state or pointer this line updates and why the invariant remains true.

`def cmp(a, b):` — Explain control flow or return format before moving on.

`if a+b > b+a: return -1` — Explain control flow or return format before moving on.

`if a+b < b+a: return 1` — Explain control flow or return format before moving on.

`return 0` — Explain control flow or return format before moving on.

`parts.sort(key=cmp_to_key(cmp))` — Explain which state or pointer this line updates and why the invariant remains true.

`out = ''.join(parts)` — Explain which state or pointer this line updates and why the invariant remains true.

`return '0' if out[0] == '0' else out` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Pairwise concatenation order determines which adjacent arrangement is larger; sorting by that ordering maximizes concatenation.

**Time / space:** O(n log n · d) with max string length d; O(n·d) auxiliary strings/output.

**Common mistake:** Sorting integers decreasing gives [3,30] okay but [3,34] incorrectly.

**Follow-up:** Change the sample to trigger the edge case: [0,0] should output "0"; ordinary numeric descending sort fails.

#### LC 451 · Sort Characters By Frequency — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/sort-characters-by-frequency/

**Question in plain English:** Return a string with characters ordered by decreasing occurrence count; equal-frequency order is arbitrary.

**Example:** "tree" → "eert" or "eetr"

**Read fast / pattern:** Sort characters by frequency, not alphabetic order.

**Algorithm before code:** Count with Counter, sort unique characters by descending count, repeat each by its count.

**Trace:** Counts e:2,t:1,r:1 → eetr.

**Edge case:** Equal frequency may yield different accepted order.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def frequencySort(self, s: str) -> str:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What quantity determines the order? | 2. Use a character counter. | 3. Repeat each key count times in descending frequency order.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def frequencySort(self, s: str) -> str:
        from collections import Counter
        freq = Counter(s)
        return ''.join(ch * cnt for ch, cnt in sorted(freq.items(), key=lambda kv: -kv[1]))
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def frequencySort(self, s: str) -> str:` — Explain control flow or return format before moving on.

`from collections import Counter` — Explain control flow or return format before moving on.

`freq = Counter(s)` — Explain which state or pointer this line updates and why the invariant remains true.

`return ''.join(ch * cnt for ch, cnt in sorted(freq.items(), key=lambda kv: -kv[1]))` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** Characters are grouped with correct multiplicity and sorted by nonincreasing group size.

**Time / space:** O(n + u log u); O(n+u) auxiliary/output.

**Common mistake:** Sorting individual characters alone ignores global frequency.

**Follow-up:** Change the sample to trigger the edge case: Equal frequency may yield different accepted order.

**Hour recap:** Compare joined strings. Ask: what input property made this approach legal? What is the loop invariant?

## H5 · Searching and Sorting Combined (60 minutes)

**First principle:** Sorted structure supports two-pointer scans and binary search; distinguish row-major sorted matrices from row/column sorted grids.

**Recognize the pattern:** Sorted pairs → opposite-moving pointers. Row-major matrix → one binary search; row/column grid → staircase walk.

**Board trace:** In [2,7,11,15], target 9 → [1,2]

**Bridge activity:** For target 9, describe how sum too small changes the pointer.

**Minute plan:** 0–7 concept; 7–15 quick exercises; 15–50 problem attempts; 50–57 review and retry; 57–60 recap. For H6, use 10-minute orientation, 40-minute timed independent test and 10-minute reflection.

### Hands-on short tasks — self-contained

#### H5 Q1 · Two pointer step

**Task:** Sorted [1,3,5,9], target=8. Starting at ends, what first pointer move and why?

**Given → expected:** 1+9=10 → right left

**Read fast:** Too large: lower the larger number.

**Teacher answer and cue:** Move right index from 3 to 2.

#### H5 Q2 · Position indexing

**Task:** On [2,7,11,15], target 9, what 1-based indices must be returned?

**Given → expected:** 2+7=9 → [1,2]

**Read fast:** Read return format.

**Teacher answer and cue:** [1,2], not [0,1].

#### H5 Q3 · Binary boundary

**Task:** Versions 1–8 with 6 first bad: mid=4 good. What is the next inclusive search interval?

**Given → expected:** [1,8],mid4 good → [5,8]

**Read fast:** Keep first true.

**Teacher answer and cue:** [5,8]

#### H5 Q4 · Flatten grid

**Task:** For a 3-column matrix, convert flat index 7 to row/col with zero-based indices.

**Given → expected:** index7, cols3 → (2,1)

**Read fast:** Use // and %.

**Teacher answer and cue:** row=2, col=1.

#### H5 Q5 · Staircase grid

**Task:** At top-right value 12 and target 9 in a row/column-sorted grid, what direction should you move?

**Given → expected:** 12>9 → left

**Read fast:** Eliminate too-large column.

**Teacher answer and cue:** Move one column left.

#### H5 Q6 · Median parity

**Task:** Find median of two sorted arrays [1,2] and [3,4]; show middle pair.

**Given → expected:** [1,2] + [3,4] → (2+3)/2=2.5

**Read fast:** Even total length → average of two middles.

**Teacher answer and cue:** 2.5

### Mandatory status — none designated in source; use competitive problems for revision

### Additional competitive / medium–advanced problems

#### LC 167 · Two Sum II - Input Array Is Sorted — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

**Question in plain English:** Find two numbers in ascending sorted array that add to target; return their 1-based positions. Exactly one solution exists.

**Example:** numbers=[2,7,11,15], target=9 → [1,2]

**Read fast / pattern:** Sorted + target sum → two pointers inward.

**Algorithm before code:** Start i=0,j=n−1; if sum too small increment i, if too large decrement j; return 1-based indices.

**Trace:** 2+15 too large → decrease j; 2+11 too large → decrease; 2+7=9.

**Edge case:** Indices are 1-based; cannot reuse same element.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What does sorted order guarantee? | 2. Try both ends. | 3. Eliminate impossible left or right candidate based on sum.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            s = numbers[i] + numbers[j]
            if s == target:
                return [i+1, j+1]
            if s < target:
                i += 1
            else:
                j -= 1
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def twoSum(self, numbers: List[int], target: int) -> List[int]:` — Explain control flow or return format before moving on.

`i, j = 0, len(numbers) - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while i < j:` — Explain control flow or return format before moving on.

`s = numbers[i] + numbers[j]` — Explain which state or pointer this line updates and why the invariant remains true.

`if s == target:` — Explain which state or pointer this line updates and why the invariant remains true.

`return [i+1, j+1]` — Explain control flow or return format before moving on.

`if s < target:` — Explain control flow or return format before moving on.

`i += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`j -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** If sum is too small, decreasing right cannot help the current left; if too large, increasing left cannot help the current right.

**Time / space:** O(n); O(1) auxiliary.

**Common mistake:** Returning 0-based positions fails the specification.

**Follow-up:** Change the sample to trigger the edge case: Indices are 1-based; cannot reuse same element.

#### LC 278 · First Bad Version — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/first-bad-version/

**Question in plain English:** An API isBadVersion(v) is false for good versions then true for bad versions. Find first bad version from 1 through n.

**Example:** n=5, first bad=4 → 4

**Read fast / pattern:** False→True monotonic boundary → binary search.

**Algorithm before code:** Use lo=1,hi=n; test mid; if bad hi=mid else lo=mid+1.

**Trace:** mid=3 good → lo=4; mid=4 bad → hi=4; answer 4.

**Edge case:** Do not implement isBadVersion: platform provides it.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Does status ever switch back to good? | 2. Search for the first true boundary. | 3. When mid is bad, keep mid in the range.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def firstBadVersion(self, n: int) -> int:` — Explain control flow or return format before moving on.

`lo, hi = 1, n` — Explain which state or pointer this line updates and why the invariant remains true.

`while lo < hi:` — Explain control flow or return format before moving on.

`mid = (lo + hi) // 2` — Explain which state or pointer this line updates and why the invariant remains true.

`if isBadVersion(mid):` — Explain control flow or return format before moving on.

`hi = mid` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`lo = mid + 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return lo` — Explain control flow or return format before moving on.

**Correctness:** First bad remains in closed [lo,hi]; each test preserves it and shortens interval.

**Time / space:** O(log n) API calls; O(1) auxiliary.

**Common mistake:** Changing hi to mid−1 can discard the first bad version.

**Follow-up:** Change the sample to trigger the edge case: Do not implement isBadVersion: platform provides it.

#### LC 74 · Search a 2D Matrix — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/search-a-2d-matrix/

**Question in plain English:** Return whether target exists in a matrix where rows are individually sorted and first of each row exceeds last of previous row.

**Example:** matrix=[[1,3,5],[7,9,11]],target=9 → True

**Read fast / pattern:** Globally row-major ordered matrix → flattened binary search.

**Algorithm before code:** Treat index i as matrix[i//cols][i%cols]; binary search over [0, rows*cols).

**Trace:** For 2×3, index 4 maps to row1 col1=9.

**Edge case:** Empty matrix; do not confuse row-major guarantee with LC 240.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Are row boundaries ordered? | 2. Map flat index to row and column. | 3. Use binary search on 0..rows*cols−1.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        rows, cols = len(matrix), len(matrix[0])
        lo, hi = 0, rows * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            x = matrix[mid // cols][mid % cols]
            if x == target:
                return True
            if x < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:` — Explain control flow or return format before moving on.

`if not matrix or not matrix[0]:` — Explain control flow or return format before moving on.

`return False` — Explain control flow or return format before moving on.

`rows, cols = len(matrix), len(matrix[0])` — Explain which state or pointer this line updates and why the invariant remains true.

`lo, hi = 0, rows * cols - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while lo <= hi:` — Explain which state or pointer this line updates and why the invariant remains true.

`mid = (lo + hi) // 2` — Explain which state or pointer this line updates and why the invariant remains true.

`x = matrix[mid // cols][mid % cols]` — Explain which state or pointer this line updates and why the invariant remains true.

`if x == target:` — Explain which state or pointer this line updates and why the invariant remains true.

`return True` — Explain control flow or return format before moving on.

`if x < target:` — Explain control flow or return format before moving on.

`lo = mid + 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`hi = mid - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return False` — Explain control flow or return format before moving on.

**Correctness:** Row-major sequence is globally increasing, so ordinary binary search is valid.

**Time / space:** O(log(mn)); O(1) auxiliary.

**Common mistake:** Applying flat binary search to LC 240 matrices is not justified.

**Follow-up:** Change the sample to trigger the edge case: Empty matrix; do not confuse row-major guarantee with LC 240.

#### LC 240 · Search a 2D Matrix II — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/search-a-2d-matrix-ii/

**Question in plain English:** Find target in a grid with rows ascending left→right and columns ascending top→bottom; rows need not form one global sorted sequence.

**Example:** [[1,4,7],[2,5,8],[3,6,9]], target=6 → True

**Read fast / pattern:** Each row/column sorted, not globally row-major → staircase search.

**Algorithm before code:** Start top-right; if too large move left, if too small move down.

**Trace:** At 7>6 move left to 4<6; move down to 5<6; down to 6.

**Edge case:** Flat binary search is invalid without row-major ordering.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Which corner lets one comparison eliminate a row or column? | 2. Start at top-right. | 3. Large → left, small → down.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        r, c = 0, len(matrix[0]) - 1
        while r < len(matrix) and c >= 0:
            x = matrix[r][c]
            if x == target:
                return True
            if x > target:
                c -= 1
            else:
                r += 1
        return False
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:` — Explain control flow or return format before moving on.

`if not matrix or not matrix[0]:` — Explain control flow or return format before moving on.

`return False` — Explain control flow or return format before moving on.

`r, c = 0, len(matrix[0]) - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while r < len(matrix) and c >= 0:` — Explain which state or pointer this line updates and why the invariant remains true.

`x = matrix[r][c]` — Explain which state or pointer this line updates and why the invariant remains true.

`if x == target:` — Explain which state or pointer this line updates and why the invariant remains true.

`return True` — Explain control flow or return format before moving on.

`if x > target:` — Explain control flow or return format before moving on.

`c -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`r += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return False` — Explain control flow or return format before moving on.

**Correctness:** At top-right, a too-large value eliminates its column bottomward; a too-small value eliminates its row leftward.

**Time / space:** O(m+n); O(1) auxiliary.

**Common mistake:** Flattened binary search assumes an ordering not promised here.

**Follow-up:** Change the sample to trigger the edge case: Flat binary search is invalid without row-major ordering.

#### LC 4 · Median of Two Sorted Arrays — Additional · Hard

Open / Run / Submit: https://leetcode.com/problems/median-of-two-sorted-arrays/

**Question in plain English:** Find the median of two individually sorted arrays without merging them; target O(log(m+n)) time.

**Example:** [1,3] and [2] → 2.0

**Read fast / pattern:** Sorted partition → binary search shorter array.

**Algorithm before code:** Partition combined length into balanced left and right halves; binary search cut in shorter list until left maxima<=right minima.

**Trace:** [1,3] and [2]: left side {1,2}, right {3}, median 2.

**Edge case:** Empty one array; odd/even combined length; careful sentinels.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. How many elements belong on the left of median? | 2. Binary-search a cut in shorter array. | 3. Test max(left) <= min(right) across both arrays.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        m, n = len(a), len(b)
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2
            j = (m + n + 1) // 2 - i
            al = a[i-1] if i else float('-inf')
            ar = a[i] if i < m else float('inf')
            bl = b[j-1] if j else float('-inf')
            br = b[j] if j < n else float('inf')
            if al <= br and bl <= ar:
                if (m+n) % 2:
                    return float(max(al, bl))
                return (max(al, bl) + min(ar, br)) / 2.0
            if al > br:
                hi = i - 1
            else:
                lo = i + 1
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:` — Explain control flow or return format before moving on.

`a, b = nums1, nums2` — Explain which state or pointer this line updates and why the invariant remains true.

`if len(a) > len(b):` — Explain control flow or return format before moving on.

`a, b = b, a` — Explain which state or pointer this line updates and why the invariant remains true.

`m, n = len(a), len(b)` — Explain which state or pointer this line updates and why the invariant remains true.

`lo, hi = 0, m` — Explain which state or pointer this line updates and why the invariant remains true.

`while lo <= hi:` — Explain which state or pointer this line updates and why the invariant remains true.

`i = (lo + hi) // 2` — Explain which state or pointer this line updates and why the invariant remains true.

`j = (m + n + 1) // 2 - i` — Explain which state or pointer this line updates and why the invariant remains true.

`al = a[i-1] if i else float('-inf')` — Explain which state or pointer this line updates and why the invariant remains true.

`ar = a[i] if i < m else float('inf')` — Explain which state or pointer this line updates and why the invariant remains true.

`bl = b[j-1] if j else float('-inf')` — Explain which state or pointer this line updates and why the invariant remains true.

`br = b[j] if j < n else float('inf')` — Explain which state or pointer this line updates and why the invariant remains true.

`if al <= br and bl <= ar:` — Explain which state or pointer this line updates and why the invariant remains true.

`if (m+n) % 2:` — Explain control flow or return format before moving on.

`return float(max(al, bl))` — Explain control flow or return format before moving on.

`return (max(al, bl) + min(ar, br)) / 2.0` — Explain control flow or return format before moving on.

`if al > br:` — Explain control flow or return format before moving on.

`hi = i - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`lo = i + 1` — Explain which state or pointer this line updates and why the invariant remains true.

**Correctness:** A valid balanced partition puts all left values <= all right values, so the middle boundary elements define median.

**Time / space:** O(log(min(m,n)+1)); O(1) auxiliary.

**Common mistake:** Merging the arrays is simpler but O(m+n), not the desired optimized bound.

**Follow-up:** Change the sample to trigger the edge case: Empty one array; odd/even combined length; careful sentinels.

**Hour recap:** Even total length → average of two middles. Ask: what input property made this approach legal? What is the loop invariant?

## H6 · Full-Length DSA Revision Test (60 minutes)

**First principle:** Rapid assessment of arrays, strings, linked lists and two-pointer reasoning; no new lecture required.

**Recognize the pattern:** Identify the return type, state invariant and worst-case complexity before coding.

**Board trace:** [1,2,3,1] → contains duplicate True

**Bridge activity:** Pick one revision prompt, state invariant before submitting.

**Minute plan:** 0–7 concept; 7–15 quick exercises; 15–50 problem attempts; 50–57 review and retry; 57–60 recap. For H6, use 10-minute orientation, 40-minute timed independent test and 10-minute reflection.

### Hands-on short tasks — self-contained

#### H6 Q1 · Duplicate check

**Task:** What does containsDuplicate([3,1,3]) return? Where can the loop stop?

**Given → expected:** [3,1,3] → True at third value

**Read fast:** Seen set.

**Teacher answer and cue:** True when second 3 is encountered.

#### H6 Q2 · Palindrome filtering

**Task:** Remove spaces and normalize case in "No x in Nixon"; is it a palindrome?

**Given → expected:** noxinnixon → True

**Read fast:** Alphanumeric only; case-insensitive.

**Teacher answer and cue:** "noxinnixon"; True.

#### H6 Q3 · Pointer reversal

**Task:** In reversing 1→2→3, after reversing the first node, what are prev and cur?

**Given → expected:** prev=1→None, cur=2→3

**Read fast:** Save nxt first.

**Teacher answer and cue:** prev points to node 1 (next None); cur points to node 2.

#### H6 Q4 · Three-sum duplicates

**Task:** On [-1,-1,0,1], which unique zero triplet appears?

**Given → expected:** [-1,-1,0,1] → [-1,0,1] once

**Read fast:** Sort and skip duplicates.

**Teacher answer and cue:** [-1,0,1] exactly once.

#### H6 Q5 · Container area

**Task:** For height=[2,5,4], compute area using indices (0,2); compare with (1,2).

**Given → expected:** (0,2)=4, (1,2)=4

**Read fast:** Area=width×min heights.

**Teacher answer and cue:** Both areas are 4.

#### H6 Q6 · Rainwater mini

**Task:** How much water does [3,0,2] trap? Explain height over middle.

**Given → expected:** [3,0,2] → 2

**Read fast:** Bound by shorter side maximum.

**Teacher answer and cue:** 2 units at the middle: min(3,2)−0=2.

### Mandatory status — none designated in source; use competitive problems for revision

### Additional competitive / medium–advanced problems

#### LC 217 · Contains Duplicate — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/contains-duplicate/

**Question in plain English:** Return whether any value appears at least twice in the array.

**Example:** [1,2,3,1] → True

**Read fast / pattern:** Repeated membership query → set.

**Algorithm before code:** Scan values, return true on existing set entry; otherwise add it.

**Trace:** See 1,2,3; second 1 is already in seen.

**Edge case:** Empty list returns false.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. How do you remember past values? | 2. Use a set, not a sorted copy. | 3. Check before inserting.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def containsDuplicate(self, nums: List[int]) -> bool:` — Explain control flow or return format before moving on.

`seen = set()` — Explain which state or pointer this line updates and why the invariant remains true.

`for x in nums:` — Explain control flow or return format before moving on.

`if x in seen:` — Explain control flow or return format before moving on.

`return True` — Explain control flow or return format before moving on.

`seen.add(x)` — Explain control flow or return format before moving on.

`return False` — Explain control flow or return format before moving on.

**Correctness:** If a value reappears, it was inserted earlier; if none reappear all values are unique.

**Time / space:** O(n) expected; O(n) auxiliary.

**Common mistake:** Nested pair comparisons waste O(n²) time.

**Follow-up:** Change the sample to trigger the edge case: Empty list returns false.

#### LC 125 · Valid Palindrome — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/valid-palindrome/

**Question in plain English:** Ignore non-alphanumeric characters and case; decide if remaining characters read the same forward and backward.

**Example:** "A man, a plan, a canal: Panama" → True

**Read fast / pattern:** Symmetric comparisons under filtering → two pointers.

**Algorithm before code:** Advance left/right past ignored chars; compare case-folded letters; move inward.

**Trace:** A...a, m...m, a...a after skipping spaces and commas.

**Edge case:** Empty filtered string is a palindrome; case insensitive.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Which characters count? | 2. Use one pointer at each end. | 3. Skip nonalphanumeric before comparing.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1
        while i < j:
            if not s[i].isalnum():
                i += 1
            elif not s[j].isalnum():
                j -= 1
            elif s[i].lower() != s[j].lower():
                return False
            else:
                i += 1
                j -= 1
        return True
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def isPalindrome(self, s: str) -> bool:` — Explain control flow or return format before moving on.

`i, j = 0, len(s) - 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while i < j:` — Explain control flow or return format before moving on.

`if not s[i].isalnum():` — Explain control flow or return format before moving on.

`i += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`elif not s[j].isalnum():` — Explain control flow or return format before moving on.

`j -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`elif s[i].lower() != s[j].lower():` — Explain which state or pointer this line updates and why the invariant remains true.

`return False` — Explain control flow or return format before moving on.

`else:` — Explain control flow or return format before moving on.

`i += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`j -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return True` — Explain control flow or return format before moving on.

**Correctness:** Every compared pair must match under normalization; skipping ignored characters does not affect the palindrome property.

**Time / space:** O(n); O(1) auxiliary.

**Common mistake:** Comparing punctuation or case directly rejects valid strings.

**Follow-up:** Change the sample to trigger the edge case: Empty filtered string is a palindrome; case insensitive.

#### LC 206 · Reverse Linked List — Additional · Easy

Open / Run / Submit: https://leetcode.com/problems/reverse-linked-list/

**Question in plain English:** Reverse the direction of every next pointer and return the new head.

**Example:** 1→2→3 → 3→2→1

**Read fast / pattern:** Pointer reversal → prev/current/next state.

**Algorithm before code:** Save next node; point current.next to prev; advance prev and current.

**Trace:** 1.next=None; 2.next=1; 3.next=2.

**Edge case:** Empty and single-node list; save next before changing pointer.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Which pointer will be lost? | 2. Maintain previous, current and saved next. | 3. Return prev, not the original head.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, cur = None, head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        return prev
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:` — Explain control flow or return format before moving on.

`prev, cur = None, head` — Explain which state or pointer this line updates and why the invariant remains true.

`while cur:` — Explain control flow or return format before moving on.

`nxt = cur.next` — Explain which state or pointer this line updates and why the invariant remains true.

`cur.next = prev` — Explain which state or pointer this line updates and why the invariant remains true.

`prev = cur` — Explain which state or pointer this line updates and why the invariant remains true.

`cur = nxt` — Explain which state or pointer this line updates and why the invariant remains true.

`return prev` — Explain control flow or return format before moving on.

**Correctness:** At each iteration prev heads the reversed prefix, cur heads untouched suffix; moving one node preserves this invariant.

**Time / space:** O(n); O(1) auxiliary.

**Common mistake:** Setting cur.next first without saving nxt loses the rest of the list.

**Follow-up:** Change the sample to trigger the edge case: Empty and single-node list; save next before changing pointer.

#### LC 15 · 3Sum — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/3sum/

**Question in plain English:** Return all distinct triplets of values with sum zero, with no repeated triplets.

**Example:** [-1,0,1,2,-1,-4] → [[-1,-1,2],[-1,0,1]]

**Read fast / pattern:** Triplets + unique + target sum → sort, fix one, two pointers.

**Algorithm before code:** Sort values. For each first value once, run two pointers on suffix; skip duplicate pairs after match.

**Trace:** Sorted [-4,-1,-1,0,1,2]; fix -1 and locate (-1,2) and (0,1).

**Edge case:** Skip duplicate first and pair values; distinct indices needed.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Why sort first? | 2. Fix first element and seek pair summing -first. | 3. Skip repeated fixed values and repeated matches.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        for i in range(len(nums)-2):
            if i and nums[i] == nums[i-1]:
                continue
            l, r = i+1, len(nums)-1
            while l < r:
                s = nums[i]+nums[l]+nums[r]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    ans.append([nums[i],nums[l],nums[r]])
                    l += 1; r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
        return ans
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def threeSum(self, nums: List[int]) -> List[List[int]]:` — Explain control flow or return format before moving on.

`nums.sort()` — Explain control flow or return format before moving on.

`ans = []` — Explain which state or pointer this line updates and why the invariant remains true.

`for i in range(len(nums)-2):` — Explain control flow or return format before moving on.

`if i and nums[i] == nums[i-1]:` — Explain which state or pointer this line updates and why the invariant remains true.

`continue` — Explain control flow or return format before moving on.

`l, r = i+1, len(nums)-1` — Explain which state or pointer this line updates and why the invariant remains true.

`while l < r:` — Explain control flow or return format before moving on.

`s = nums[i]+nums[l]+nums[r]` — Explain which state or pointer this line updates and why the invariant remains true.

`if s < 0:` — Explain control flow or return format before moving on.

`l += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`elif s > 0:` — Explain control flow or return format before moving on.

`r -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`ans.append([nums[i],nums[l],nums[r]])` — Explain control flow or return format before moving on.

`l += 1; r -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while l < r and nums[l] == nums[l-1]:` — Explain which state or pointer this line updates and why the invariant remains true.

`l += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`while l < r and nums[r] == nums[r+1]:` — Explain which state or pointer this line updates and why the invariant remains true.

`r -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return ans` — Explain control flow or return format before moving on.

**Correctness:** Sorted two-pointer scan enumerates each feasible pair for a fixed first value; duplicate skipping enforces uniqueness.

**Time / space:** O(n²); O(1) auxiliary excluding output (sorting stack may vary).

**Common mistake:** Without skipping duplicates, repeated triplets appear.

**Follow-up:** Change the sample to trigger the edge case: Skip duplicate first and pair values; distinct indices needed.

#### LC 11 · Container With Most Water — Additional · Medium

Open / Run / Submit: https://leetcode.com/problems/container-with-most-water/

**Question in plain English:** Choose two vertical lines to form the container with maximum area: width times the shorter height.

**Example:** [1,8,6,2,5,4,8,3,7] → 49

**Read fast / pattern:** Max area between ends → two-pointer elimination.

**Algorithm before code:** Compute area; move shorter wall inward because same wall with narrower width cannot improve.

**Trace:** At heights 1 and 7 area 8; move left; heights 8 and 7 width 7 gives 49.

**Edge case:** Equal walls: move either; width uses index difference.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def maxArea(self, height: List[int]) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. What determines area? | 2. Start with widest possible pair. | 3. Move the shorter wall each time.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def maxArea(self, height: List[int]) -> int:
        i, j = 0, len(height)-1
        best = 0
        while i < j:
            best = max(best, (j-i)*min(height[i],height[j]))
            if height[i] <= height[j]:
                i += 1
            else:
                j -= 1
        return best
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def maxArea(self, height: List[int]) -> int:` — Explain control flow or return format before moving on.

`i, j = 0, len(height)-1` — Explain which state or pointer this line updates and why the invariant remains true.

`best = 0` — Explain which state or pointer this line updates and why the invariant remains true.

`while i < j:` — Explain control flow or return format before moving on.

`best = max(best, (j-i)*min(height[i],height[j]))` — Explain which state or pointer this line updates and why the invariant remains true.

`if height[i] <= height[j]:` — Explain which state or pointer this line updates and why the invariant remains true.

`i += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`j -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return best` — Explain control flow or return format before moving on.

**Correctness:** Moving the shorter wall discards only pairs whose width decreases without improving their limiting height.

**Time / space:** O(n); O(1) auxiliary.

**Common mistake:** Always moving the taller wall can miss a larger area.

**Follow-up:** Change the sample to trigger the edge case: Equal walls: move either; width uses index difference.

#### LC 42 · Trapping Rain Water — Additional · Hard

Open / Run / Submit: https://leetcode.com/problems/trapping-rain-water/

**Question in plain English:** Given bar heights, compute total units of rainwater trapped between them.

**Example:** [0,1,0,2,1,0,1,3,2,1,2,1] → 6

**Read fast / pattern:** Trapped water = min(max left,max right)−height → two pointers.

**Algorithm before code:** Track leftMax and rightMax; process smaller side because its max determines trapped water there.

**Trace:** [2,0,2] at middle has min(2,2)-0 = 2 units.

**Edge case:** One or two bars trap nothing; never add negative water.

**LeetCode-style starter (reconstructed, not the verified live editor):**

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        # TODO: implement the algorithm
        pass
```

**Hints:** 1. Which two barriers trap water above a column? | 2. Record best wall encountered on each side. | 3. Process the lower pointer side and accumulate max−height.

**Teacher teaching cue:** Ask which invariant must hold after one iteration. Make a student predict the next variable update before showing code.

**Completed Python reference:**

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height)-1
        left_max = right_max = 0
        ans = 0
        while l <= r:
            if height[l] <= height[r]:
                left_max = max(left_max, height[l])
                ans += left_max - height[l]
                l += 1
            else:
                right_max = max(right_max, height[r])
                ans += right_max - height[r]
                r -= 1
        return ans
```

**Line-by-line instructor walkthrough:**

`class Solution:` — Explain control flow or return format before moving on.

`def trap(self, height: List[int]) -> int:` — Explain control flow or return format before moving on.

`l, r = 0, len(height)-1` — Explain which state or pointer this line updates and why the invariant remains true.

`left_max = right_max = 0` — Explain which state or pointer this line updates and why the invariant remains true.

`ans = 0` — Explain which state or pointer this line updates and why the invariant remains true.

`while l <= r:` — Explain which state or pointer this line updates and why the invariant remains true.

`if height[l] <= height[r]:` — Explain which state or pointer this line updates and why the invariant remains true.

`left_max = max(left_max, height[l])` — Explain which state or pointer this line updates and why the invariant remains true.

`ans += left_max - height[l]` — Explain which state or pointer this line updates and why the invariant remains true.

`l += 1` — Explain which state or pointer this line updates and why the invariant remains true.

`else:` — Explain control flow or return format before moving on.

`right_max = max(right_max, height[r])` — Explain which state or pointer this line updates and why the invariant remains true.

`ans += right_max - height[r]` — Explain which state or pointer this line updates and why the invariant remains true.

`r -= 1` — Explain which state or pointer this line updates and why the invariant remains true.

`return ans` — Explain control flow or return format before moving on.

**Correctness:** At the lower boundary, an opposite barrier at least that high exists, so its side maximum fixes water contribution.

**Time / space:** O(n); O(1) auxiliary.

**Common mistake:** Summing from neighbors alone ignores taller barriers further away.

**Follow-up:** Change the sample to trigger the edge case: One or two bars trap nothing; never add negative water.

**Hour recap:** Bound by shorter side maximum. Ask: what input property made this approach legal? What is the loop invariant?

## Day-end recognition / exam transfer

Contrast LC 74 and LC 240; LC 349 and LC 350; LC 703 and LC 215. Explain why these superficially similar problems demand different code. Record Accepted status only after LeetCode submission.

## Instructor-only safety note

The source contains no mandatory assignments for H5–H6. The advanced questions are listed for practice and exam transfer, not guaranteed to fit 60 minutes. Keep solutions private.

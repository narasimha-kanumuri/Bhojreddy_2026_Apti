# Bhojireddy College Aptitude — Day 2 Content Document

**Full curriculum targets:** Pipes & Cisterns 60 min · Time & Distance 120 min · Boats & Streams 60 min · Permutations, Combinations & Probability 120 min.

**Revised live six-hour route:** Orientation 10 min · Day 1 recap 20 min · Round 1 180 min · Round 2 90 min · Round 3 flex 60 min = 360 min. The 30 minutes removed from Day 2 Round 3 remains in the content pack and is assigned to flex/homework.

**Zero-knowledge rule:** every method is taught before use through Decode → Try small → Slow way → Pattern → Why → Try it → Remember. Every student question has at least three explanation methods, a full solution, answer, independent check, common mistake and teacher cue.

---

# Aptitude · Day 2 — Teacher Backup

**Source:** generated automatically from `day2.js`. Same section/card order and same IDs as the password teacher view.
**Contains:** complete teaching sequence, cues, all explanation methods, answers, checks, common mistakes and bug repairs.
 
## Orientation · Day 2 map

*10 minutes · included in the six-hour live route*

### Yesterday's engine, today's roads (`o-01`)

Day 1 gave us one reusable engine: rate × time = total. Today we move that engine through water, roads and counting.🚰 Pipes
Time & Work with filling positive and leaking negative.🚗 Time & Distance
Rate becomes speed; total becomes distance.🚤 Boats
Speed changes because the river helps or fights.🎲 P/C/P
Count possible outcomes first; probability is the wanted share.Swipe the cards ↔

**Teacher cues:**
- **SAY / CUSTOM CUE:** “One engine, four rooms. Rate times time gives a total; counting gives the probability denominator.”

### The revised six-hour live route (`o-02`)

Block | Minutes | What changed | 
Orientation | 10 | Day 2 map | 
Day 1 recap | 20 | KEYs + CI picker + skipped EXIT_01–04 | 
Round 1 | 180 | Day 2 foundations | 
Round 2 | 90 | Day 2 multi-condition depth | 
Round 3 flex | 60 | Reduced from 90; advanced overflow goes to homework | 
Total | 360 | Exactly 6 hours | 

Curriculum note: the full Day 2 content pack still contains the original 60/120/60/120-minute topic depth. For this live class, 30 minutes of advanced Round 3 flex moves to homework so the skipped Day 1 work is recovered without extending the day.

**Teacher cues:**
- **SAY / CUSTOM CUE:** “We will repair the skipped Day 1 exit first, then enter today's rooms. Round 3 is our flex source.”

### How every card works (`o-03`)

1 · Decode
Underline units, direction and what is asked.2 · Try small
Use tiny friendly numbers.3 · Slow way
Table or diagram; no magic step.4 · Pattern + why
Earn the formula from the slow way.5 · Check
Independent route and sanity test.

**Method/setup poll:** When a formula appears, what should have happened first?
- A. Memorise it
- B. Derive it from a small case
- C. Search online
- D. Skip the units

**Correct poll choice:** B. Derive it from a small case
**Poll feedback:** A formula is compressed reasoning. We unpack it before using it.

### The two-screen contract (`o-04`)

Projector / students
Try first, vote, then reveal one line at a time.Teacher phone
Double-tap the title, enter today's password, and every answer/cue opens.Use Shift+P for projector size. Space or → reveals; ← goes back. Wrong answers are evidence, not embarrassment.

**Teacher cues:**
- **SAY / CUSTOM CUE:** “I will not reward speed without a check. I will reward a clear first move.”

## Day 1 Recap · recover the skipped exit

*20 minutes · taken from Day 2 Round 3 flex*

### Simple Interest · exact Day 1 wording (`key-si`)

**Teacher cues:**
- **SAY / CUSTOM CUE:** ASK: “What stays unchanged every year?” WAIT for “the original principal.”

**Step-by-step board / reveal sequence:**

1. Simple interest grows only on the original principal—every year adds the exact same slice: R% of P.

**Remember:** Simple interest grows only on the original principal—every year adds the exact same slice: R% of P.

### Compound Interest · exact Day 1 wording (`key-ci`)

**Teacher cues:**
- **SAY / CUSTOM CUE:** ASK: “What enters the pot before the next period?” WAIT for “last period's interest.”

**Step-by-step board / reveal sequence:**

1. Compound interest adds last period's interest to the principal—every period scales the whole pot by (1 + r/n).

**Remember:** Compound interest adds last period's interest to the principal—every period scales the whole pot by (1 + r/n).

### Time & Work · exact Day 1 wording (`key-tw`)

**Teacher cues:**
- **SAY / CUSTOM CUE:** ASK: “Why are we allowed to choose the total work?” WAIT for “the scale changes, not the time answer.”

**Step-by-step board / reveal sequence:**

1. Work is rate times time; pick a divisible total-work number so every worker's daily output is a clean integer.

**Remember:** Work is rate times time; pick a divisible total-work number so every worker's daily output is a clean integer.

### Time & Work becomes Pipes & Cisterns (`d1-pipes-bridge`)

Builder / inlet
Positive work: adds bricks or water.Breaker / leak
Negative work: removes bricks or water.Day 1 TW_R3_01(b) used a wall-breaker with negative work. Today a leak is the same mathematical role: a negative rate. This is the direct bridge into Pipes & Cisterns.

**Teacher cues:**
- **SAY / CUSTOM CUE:** SAY: “Yesterday's breaker is today's leak. The story changes; the signed-rate model does not.”

### AB, Ratio or Tree? (`d1-ci-picker`)

**Student-facing prompt:** Which Day 1 compound-interest tool fits which shape?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** First ask what the rate looks like and what the question asks.
2. **Try small —** 10% for 2 years is a clean whole-number rate over two periods → AB.
3. **Slow way —** You see | Choose | Reason | 
Whole-number rates, usually 2 years | AB | a+b+ab/100 compresses two successive changes | 
Rate is a neat fraction such as 1/6 or 1/7 | Ratio / Power | n becomes n+1 each period | 
Nth-year interest or CI−SI | Tree / Box | One column shows one year's boxes | 
Unsure | Year table | The slow table always works |
4. **Pattern —** Rate type + requested output selects the tool.
5. **Why —** All three tools compress the same year-by-year snowball; they do not create different answers.
6. **Check —** If a shortcut feels forced, return to the slow table.

**Mini-practice:** 16⅔% for 3 years: which tool?  
**Mini-practice answer:** Ratio / Power, because 16⅔%=1/6 → 6³:7³.

**Remember:** AB for clean successive percentages; Ratio for neat fractional rates; Tree for year-specific interest or CI−SI.

### EXIT_01 (`exit-01`)

**Student-facing prompt:** Write the 3 core takeaway rules (one each for Simple Interest, Compound Interest, and Time & Work) in your own words from memory.

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Rebuild each method from the object it tracks: original principal, growing pot, and work rate.
- **WATCH FOR:** Writing only formulas without the meaning or condition.
- **SAY / CUSTOM CUE:** ASK: “No notes: one sentence per room.” WAIT 45 seconds. SAY the locked wording only after three students share.

**Idea / recovery hint:** Rebuild each method from the object it tracks: original principal, growing pot, and work rate.

**Step-by-step board / reveal sequence:**

1. **Decode —** SI asks what stays fixed: the original principal.
2. **Slow way —** CI asks what enters the next period: last period's interest joins the pot.
3. **Slow way —** Time & Work asks what accumulates: rate × time, often using a divisible total.
4. **Check —** Your sentence must tell a classmate what to do, not only name the topic.

**Explanation methods:**

1. **See it** — Draw a flat SI staircase, a growing CI staircase, and equal work bricks.
2. **Say it as a story** — SI is fixed rent; CI is a snowball; T&W is workers laying bricks per day.
3. **Write it mathematically** — SI: I=PRT/100 on P; CI: A=P(1+r/n)^(nT); Work=rate×time.

**Answer:** SI: same slice of original P · CI: scale the growing pot each period · T&W: work = rate × time using a convenient divisible total

**Independent check:** Each statement reconstructs the matching first move.

**Common mistake / watch for:** Writing only formulas without the meaning or condition.

### EXIT_02 (`exit-02`)

**Student-facing prompt:** Which compound interest method (Tree, AB successive percentage, or Ratio/Cube) should you pick for 16 2/3% over 3 years, and why?

**Prerequisite TOOL cards:** `d1-ci-picker`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Turn 16⅔% into a friendly fraction before choosing.
- **WATCH FOR:** Choosing Tree merely because there are three years; Tree is strongest for year-specific interest or CI−SI.
- **SAY / CUSTOM CUE:** ASK: “What feature of the rate chooses the tool?” WAIT for “it is 1/6.”

**Method/setup poll:** Commit to the method before calculating:
- A. Tree
- B. AB
- C. Ratio / Cube
- D. Simple Interest

**Correct poll choice:** C. Ratio / Cube
**Poll feedback:** 16⅔%=1/6, so the ratio grows from 6 to 7 each year.

**Idea / recovery hint:** Turn 16⅔% into a friendly fraction before choosing.

**Step-by-step board / reveal sequence:**

1. **Decode —** 16⅔%=(50/3)%=1/6.
2. **Try small —** ₹6 earns ₹1 and becomes ₹7 in one year.
3. **Pattern —** Three years means ×7/6 three times → start:end=6³:7³=216:343.
4. **Why —** The fractional rate creates clean integer parts; Ratio avoids repeating decimals.
5. **Check —** A year table would multiply by 7/6 three times and reach the same ratio.

**Explanation methods:**

1. **See it** — Six equal starting blocks become seven each year; repeat the block scaling three times.
2. **Say it as a story** — Every six seeds become seven plants each season; three seasons repeat the same multiplier.
3. **Write it mathematically** — 16⅔%=1/6 → (1+1/6)³=(7/6)³, so Ratio / Cube.

**Answer:** Ratio / Cube

**Independent check:** 6³:7³ is exactly the three-period multiplier (7/6)³.

**Common mistake / watch for:** Choosing Tree merely because there are three years; Tree is strongest for year-specific interest or CI−SI.

### EXIT_03 (`exit-03`)

**Student-facing prompt:** Spot the hidden bug in this claim: “A sum doubles in 6 years at simple interest, so it becomes 4 times in 12 years.”

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** At simple interest, scale only the interest added from zero—not the amount that already includes the original principal.
- **WATCH FOR:** Treating Amount as a line that starts at zero. Only SI interest starts at zero.
- **SAY / CUSTOM CUE:** ASK: “What quantity is zero on day zero?” WAIT for “interest.”

**Idea / recovery hint:** At simple interest, scale only the interest added from zero—not the amount that already includes the original principal.

**Step-by-step board / reveal sequence:**

1. **Decode —** Doubles means Amount=2P, so Interest=P after 6 years.
2. **Slow way —** Four times means Amount=4P, so Interest=3P.
3. **Pattern —** If 1P interest takes 6 years, 3P interest takes 18 years.
4. **Check —** Take P=100. Rate is 100/6% per year; after18 years interest=300, amount=400=4P.

**Explanation methods:**

1. **See it** — A height starts at P, while the added growth starts at 0; scale the growth line.
2. **Say it as a story** — A plant already 1 m tall must grow 1 m to double but 3 m to quadruple.
3. **Write it mathematically** — 2P amount→I=P in6 y; 4P amount→I=3P→18 y.

**Answer:** The claim scales the Amount; the correct time is 18 years.

**Independent check:** Substitute P=100 and verify the amount reaches 400 only at 18 years.

**Common mistake / watch for:** Treating Amount as a line that starts at zero. Only SI interest starts at zero.

### EXIT_04 (`exit-04`)

**Student-facing prompt:** Find the compound interest on ₹4,000 at 10% p.a. compounded half-yearly for 1 year.

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Half-yearly changes both the period rate and the number of periods.
- **WATCH FOR:** Applying10% twice gives ₹840 and silently turns a 10% annual promise into 21%.
- **SAY / CUSTOM CUE:** ASK: “What two quantities change together when the compounding period changes?” WAIT for “rate per period and number of periods.”

**Method/setup poll:** 10% p.a. compounded half-yearly means…
- A. 10% twice
- B. 5% twice
- C. 5% once
- D. 20% once

**Correct poll choice:** B. 5% twice
**Poll feedback:** The annual rate is split across two half-years.

**Idea / recovery hint:** Half-yearly changes both the period rate and the number of periods.

**Step-by-step board / reveal sequence:**

1. **Decode —** Rate per half-year=10%/2=5%; number of half-years=2.
2. **Slow way —** First half: 5% of4,000=200 → pot4,200.
3. **Slow way —** Second half: 5% of4,200=210 → pot4,410.
4. **Slow way —** CI=4,410−4,000=410.
5. **Pattern —** AB check:5+5+(5×5)/100=10.25%; 10.25% of4,000=410.

**Explanation methods:**

1. **See it** — Split one year into two boxes; each box is labelled5%, not10%.
2. **Say it as a story** — A yearly cake of10% is cut into two half-year slices of5%; the second slice acts on the larger pot.
3. **Write it mathematically** — A=4000(1+0.10/2)^2=4410; CI=410.

**Answer:** ₹410

**Independent check:** Year-table and AB successive-percentage methods both give ₹410.

**Common mistake / watch for:** Applying10% twice gives ₹840 and silently turns a 10% annual promise into 21%.

## Entry Recall · four prerequisites

*Round 1 time · each item belongs to its topic*

### RECALL-P (`diag-p`)

**Student-facing prompt:** A pipe fills 1/12 of a tank per hour, another fills 1/18, and a leak drains 1/36. What fraction of the tank changes in one hour?

**Visual:** Tank with two inlet pipes and one leak

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Fills are positive; the leak is negative. Use one common denominator.
- **WATCH FOR:** Adding the leak as positive.

**Idea / recovery hint:** Fills are positive; the leak is negative. Use one common denominator.

**Step-by-step board / reveal sequence:**

1. **Decode —** Net rate = 1/12 + 1/18 − 1/36.
2. **Slow way —** LCM 36: 3/36 + 2/36 − 1/36 = 4/36.
3. **Pattern —** 4/36 = 1/9 of the tank per hour.

**Explanation methods:**

1. **See it** — Draw 36 equal tank parts: +3, +2, −1 leaves +4.
2. **Say it as a story** — Two taps pour in 5 cups while a crack loses 1 cup; the tank keeps 4.
3. **Write it mathematically** — 1/12 + 1/18 − 1/36 = (3+2−1)/36 = 1/9.

**Answer:** 1/9 tank per hour

**Independent check:** In 9 hours, 9 × 1/9 = one full tank.

**Common mistake / watch for:** Adding the leak as positive.

### RECALL-TD (`diag-td`)

**Student-facing prompt:** Convert 72 km/h to metres per second.

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Convert 1 kilometre to 1,000 metres and 1 hour to 3,600 seconds.
- **WATCH FOR:** Multiplying by 18/5 in the wrong direction.

**Idea / recovery hint:** Convert 1 kilometre to 1,000 metres and 1 hour to 3,600 seconds.

**Step-by-step board / reveal sequence:**

1. **Slow way —** 72 km/h = 72,000 m / 3,600 s.
2. **Slow way —** 72,000 ÷ 3,600 = 20.
3. **Pattern —** So km/h → m/s means × 5/18.

**Explanation methods:**

1. **See it** — Write 72,000 m above 3,600 s and cancel two zeros.
2. **Say it as a story** — A one-hour video has 3,600 one-second frames; share 72 km across them.
3. **Write it mathematically** — 72 × 1000/3600 = 72 × 5/18 = 20 m/s.

**Answer:** 20 m/s

**Independent check:** 20 × 18/5 = 72 km/h.

**Common mistake / watch for:** Multiplying by 18/5 in the wrong direction.

### RECALL-B (`diag-b`)

**Student-facing prompt:** A boat moves at 8 km/h in still water and the stream is 2 km/h. Predict its downstream and upstream speeds.

**Visual:** Boat moving with and against stream

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** With the current, speeds help each other; against it, the current removes speed.
- **WATCH FOR:** Swapping plus and minus.

**Idea / recovery hint:** With the current, speeds help each other; against it, the current removes speed.

**Step-by-step board / reveal sequence:**

1. **Pattern —** Downstream = 8 + 2 = 10.
2. **Pattern —** Upstream = 8 − 2 = 6.

**Explanation methods:**

1. **See it** — Two arrows in the same direction add; opposite arrows subtract.
2. **Say it as a story** — Walking on a moving walkway: it helps one way and fights the other.
3. **Write it mathematically** — D = b+s; U = b−s → 10 and 6.

**Answer:** 10 km/h downstream; 6 km/h upstream

**Independent check:** Their average is 8, the still-water speed.

**Common mistake / watch for:** Swapping plus and minus.

### RECALL-PCP (`diag-pcp`)

**Student-facing prompt:** How many unordered pairs can be chosen from 6 students?

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** List pairs for a tiny class first; AB and BA are the same pair.
- **WATCH FOR:** Answering 30 by counting AB and BA separately.

**Idea / recovery hint:** List pairs for a tiny class first; AB and BA are the same pair.

**Step-by-step board / reveal sequence:**

1. **Try small —** Student A can pair with 5; B with 4 new people; then 3, 2, 1.
2. **Slow way —** 5+4+3+2+1 = 15 pairs.
3. **Pattern —** 6C2 = 6×5/(2×1) = 15.

**Explanation methods:**

1. **See it** — Draw 6 dots and connect every pair: 15 edges.
2. **Say it as a story** — A handshake is shared; A-with-B is not a new handshake when B names A.
3. **Write it mathematically** — 6C2 = 6!/(2!4!) = 15.

**Answer:** 15 pairs

**Independent check:** There are 6×5=30 ordered captain/vice pairs; forgetting order halves them to 15.

**Common mistake / watch for:** Answering 30 by counting AB and BA separately.

## Toolkit · one engine and unit discipline

*Use before the four rooms*

### Rate × time = total (`d2-rate`)

**Student-facing prompt:** Why does the same shape solve work, tanks and travel?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** A rate says how much changes in ONE unit of time: 3 bricks/day, 1/6 tank/hour, 20 km/hour.
2. **Try small —** 3 bricks each day for 4 days gives 3+3+3+3 = 12 bricks.
3. **Slow way —** Time | 1 | 2 | 3 | 4 | 
Total at 3 each time | 3 | 6 | 9 | 12 |
4. **Pattern —** Repeated addition becomes multiplication: total = rate × time.
5. **Why —** If the rate is steady, every equal time slice contributes the same amount.
6. **Check —** Reverse it: time = total ÷ rate; rate = total ÷ time.

**Mini-practice:** A tap fills 5 litres/minute for 7 minutes. Total?  
**Mini-practice answer:** 5 × 7 = 35 litres.

**Remember:** Name the rate, match the time unit, then use total = rate × time.

### Units are part of the number (`d2-units`)

**Student-facing prompt:** Why can we not multiply 60 km/h by 30 minutes directly?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** The slash in km/h means ‘for each hour’. The time must therefore be hours.
2. **Try small —** 30 minutes = 1/2 hour, so 60 km/h for 30 min = 60 × 1/2 = 30 km.
3. **Slow way —** 60 km/hour × 30 minutes × (1 hour/60 minutes) = 30 km. Minutes and hours cancel.
4. **Pattern —** Convert first, calculate second, attach the surviving unit.
5. **Why —** Multiplication only compares matching-sized time pieces.

**Mini-practice:** 15 m/s for 20 seconds?  
**Mini-practice answer:** 15 × 20 = 300 m.

**Remember:** Never mix hours with minutes or kilometres with metres inside one calculation.

## Round 1 · Pipes & Cisterns

*Foundations · 30 minutes*

### Capacity parts: fills are +, leaks are − (`p-t1`)

**Student-facing prompt:** How do we turn fill-times into clean hourly work?

**Visual:** Tank with two inlet pipes and one leak

**Animated explainer scenes:**
1. Empty tank
A can fill it in 12 h.
2. Choose capacity 36 parts (LCM of 12, 18, 36).
3. A fills 3 parts/h; B fills 2 parts/h.
4. The leak removes 1 part/h.
5. Net = 3 + 2 − 1 = 4 parts/h.
6. Time = 36 ÷ 4 = 9 h.

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** A fills in 12 h → rate 1/12 tank/h. A leak empties in 36 h → rate −1/36 tank/h.
2. **Try small —** A +4 cups/min and leak −1 cup/min → net +3 cups/min.
3. **Slow way —** Choose total capacity 36 parts. A=3/h, B=2/h, leak=−1/h.
4. **Pattern —** Net rate = sum of signed rates. Time = capacity ÷ net rate.
5. **Why —** A chosen capacity only rescales every rate; the final time stays unchanged.
6. **Check —** If net rate ≤ 0, the tank cannot become full from empty.

**Mini-practice:** A fills in 8 h; a leak empties in 24 h. Together?  
**Mini-practice answer:** Capacity 24: +3−1=2 parts/h → 12 h.

**Remember:** Pipes are Time & Work: inlets +, outlets −, and time = capacity ÷ net rate.

### P_R1_01 (`p-r1-01`)

**Student-facing prompt:** Pipes A and B fill a tank in 12 h and 18 h. A leak empties it in 36 h. If all are open, how long will an empty tank take to fill?

**Visual:** Tank with two inlet pipes and one leak

**Prerequisite TOOL cards:** `p-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Pick 36 tank-parts so every hourly rate is an integer.
- **WATCH FOR:** Adding 1/36 because every number in the question looks like work.

**Method/setup poll:** Which sign belongs to the leak?
- A. Positive
- B. Negative
- C. Zero
- D. Depends on tank size

**Correct poll choice:** B. Negative
**Poll feedback:** A leak removes stored water.

**Idea / recovery hint:** Pick 36 tank-parts so every hourly rate is an integer.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Capacity = LCM(12,18,36) = 36 parts.
2. **Slow way —** A=3/h, B=2/h, leak=−1/h.
3. **Slow way —** Net = 3+2−1 = 4 parts/h.
4. **Slow way —** Time = 36/4 = 9 h.
5. **Check —** 9×(1/12+1/18−1/36)=1 tank.

**Explanation methods:**

1. **See it** — 36 boxes: shade 3+2 and erase 1 each hour; 4 remain.
2. **Say it as a story** — Two taps earn 5 coins per hour while a leak spends 1; net saving is 4.
3. **Write it mathematically** — 1/T=1/12+1/18−1/36=1/9 → T=9.

**Answer:** 9 hours

**Independent check:** Fraction route gives net 1/9 tank/h, so reciprocal is 9 h.

**Common mistake / watch for:** Adding 1/36 because every number in the question looks like work.

### P_R1_02 (`p-r1-02`)

**Student-facing prompt:** A pipe fills a tank in 10 h, but a leak can empty the full tank in 15 h. How long will filling take if both remain open?

**Prerequisite TOOL cards:** `p-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The leak does not wait until the tank is full; it removes water every hour.
- **WATCH FOR:** 10+15=25 or 15−10=5; times do not add or subtract.

**Idea / recovery hint:** The leak does not wait until the tank is full; it removes water every hour.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Capacity 30 parts: pipe +3/h; leak −2/h.
2. **Slow way —** Net = 1 part/h.
3. **Slow way —** Time = 30/1 = 30 h.
4. **Check —** In 30 h the pipe supplies 3 tanks and the leak removes 2 tanks → 1 tank remains.

**Explanation methods:**

1. **See it** — A 30-mark tank gains 3 marks and loses 2 each hour.
2. **Say it as a story** — Your salary is ₹3 per hour but a fee takes ₹2; net saving is only ₹1.
3. **Write it mathematically** — Net rate=1/10−1/15=1/30, so time=30.

**Answer:** 30 hours

**Independent check:** 1/10−1/15=(3−2)/30=1/30 tank/h.

**Common mistake / watch for:** 10+15=25 or 15−10=5; times do not add or subtract.

### BUG-P1 (`p-bug-a`)

**Student-facing prompt:** A fills in 12 h and a leak empties in 36 h, so together their rate is 1/12 + 1/36 = 1/9; therefore 9 h.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Ask whether the second action creates or removes the total.
- **WATCH FOR:** Treating every worker as helpful.

**Idea / recovery hint:** Ask whether the second action creates or removes the total.

**Step-by-step board / reveal sequence:**

1. **Fix —** First wrong line: the leak was added.
2. **Fix —** 1/12−1/36=(3−1)/36=1/18 → 18 h.

**Explanation methods:**

1. **See it** — Draw the leak arrow pointing out of the tank.
2. **Say it as a story** — A thief cannot be added to the shop's sales team.
3. **Write it mathematically** — Outlet rate is negative: +1/12−1/36.

**Answer:** Flawed; correct time 18 h

**Independent check:** 18 h of inlet = 1.5 tanks, leak removes 0.5 → 1 full.

**Common mistake / watch for:** Treating every worker as helpful.

### Flip to lock the rule (`key-p`)

**Fill in:** fill = ___ ; leak = ___ ; time = capacity ÷ ___ rate  
**Expected blanks:** positive · negative · net

**Flashcards:**
- **Front:** What sign does a filling pipe get?  
  **Back:** Positive (+): it adds tank-volume per hour.
- **Front:** What sign does a leak get?  
  **Back:** Negative (−): it removes tank-volume per hour.
- **Front:** How do we find time?  
  **Back:** Capacity ÷ net signed rate.

**Step-by-step board / reveal sequence:**

1. Pipes are Time & Work with water: fill rates are positive, drain rates are negative, and the tank changes by net rate × time.

## Round 1 · Time & Distance

*Foundations · 60 minutes*

### Distance = speed × time, earned from a table (`td-t1`)

**Student-facing prompt:** Where does D = S × T come from?

**Visual:** Road distance speed and time diagram

**Animated explainer scenes:**
1. At 20 km/h, after 1 h: 20 km.
2. After 2 h: 40 km.
3. After 3 h: 60 km.
4. Equal hours add equal 20-km blocks.
5. Repeated addition compresses to D = S × T.

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Speed 20 km/h means 20 kilometres in every one hour.
2. **Try small —** 1 h→20, 2 h→40, 3 h→60.
3. **Slow way —** Time h | 0 | 1 | 2 | 3 | 
Distance km | 0 | 20 | 40 | 60 |
4. **Pattern —** Distance = 20 repeated T times → D=S×T.
5. **Why —** This requires steady average speed over the interval.
6. **Check —** Rearrange: S=D/T and T=D/S.

**Mini-practice:** A bus covers 150 km at 60 km/h. Time?  
**Mini-practice answer:** 150/60 = 2.5 h = 2 h 30 min.

**Remember:** Draw the unit triangle only after you understand: D=S×T; S=D/T; T=D/S.

### km/h ↔ m/s without magic (`td-t2`)

**Student-facing prompt:** Why are the conversion factors 5/18 and 18/5?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** 1 km=1,000 m; 1 h=3,600 s.
2. **Slow way —** 1 km/h = 1,000/3,600 m/s = 10/36 = 5/18 m/s.
3. **Pattern —** km/h→m/s: ×5/18. Reverse m/s→km/h: ×18/5.
4. **Why —** The factor is only the two unit definitions divided.
5. **Check —** 36 km/h ×5/18=10 m/s; reverse ×18/5=36.

**Mini-practice:** 90 km/h in m/s?  
**Mini-practice answer:** 90×5/18=25 m/s.

**Remember:** Write the long conversion once; use ×5/18 or ×18/5 only after the units make sense.

### TD_R1_01 (`td-r1-01`)

**Student-facing prompt:** A college bus travels 150 km at a steady 60 km/h. How long does the trip take?

**Visual:** Road distance speed and time diagram

**Prerequisite TOOL cards:** `td-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Time asks: how many 60-km hourly blocks fit into 150 km?
- **WATCH FOR:** Writing 2.5 as 2 h 50 min.

**Idea / recovery hint:** Time asks: how many 60-km hourly blocks fit into 150 km?

**Step-by-step board / reveal sequence:**

1. **Decode —** D=150 km; S=60 km/h; T is unknown.
2. **Slow way —** T=D/S=150/60=2.5 h.
3. **Slow way —** 0.5 h=30 min.
4. **Check —** 60×2.5=150.

**Explanation methods:**

1. **See it** — Mark 60, 120, then half of another 60 to reach 150.
2. **Say it as a story** — Two full 60-km ‘hour boxes’ plus half a box.
3. **Write it mathematically** — T=D/S=150/60=2.5 h=2 h 30 min.

**Answer:** 2 h 30 min

**Independent check:** Two hours covers 120 km; remaining 30 km at 60 km/h takes half an hour.

**Common mistake / watch for:** Writing 2.5 as 2 h 50 min.

### TD_R1_02 (`td-r1-02`)

**Student-facing prompt:** A bike moves at 54 km/h for 40 seconds. How many metres does it cover?

**Prerequisite TOOL cards:** `td-t2`, `d2-rate`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Convert speed to m/s because the time is in seconds.
- **WATCH FOR:** 54×40=2,160 mixes km/h with seconds.

**Method/setup poll:** Before multiplying, the speed should be in…
- A. km/min
- B. m/s
- C. m/min
- D. km/s

**Correct poll choice:** B. m/s
**Poll feedback:** The time is measured in seconds and the answer asks for metres.

**Idea / recovery hint:** Convert speed to m/s because the time is in seconds.

**Step-by-step board / reveal sequence:**

1. **Decode —** 54 km/h ×5/18=15 m/s.
2. **Slow way —** D=15×40=600 m.
3. **Check —** 40 s=1/90 h; 54×1/90=0.6 km=600 m.

**Explanation methods:**

1. **See it** — Forty 1-second boxes, each 15 m long, make 600 m.
2. **Say it as a story** — A 15-m step every second repeated 40 times.
3. **Write it mathematically** — 54×5/18=15 m/s; D=15×40=600 m.

**Answer:** 600 metres

**Independent check:** Independent hour-route gives 0.6 km.

**Common mistake / watch for:** 54×40=2,160 mixes km/h with seconds.

### Relative speed: close or open the gap (`td-t3`)

**Student-facing prompt:** Why do opposite speeds add and same-direction speeds subtract?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Try small —** Two walkers 3 and 2 m/s move toward each other. In one second, one removes 3 m of gap and the other removes 2 m: total gap loss 5 m.
2. **Slow way —** Motion | First changes gap | Second changes gap | Relative speed | 
Opposite / toward | 3 | 2 | 3+2=5 | 
Same direction | 3 | −2 | 3−2=1 |
3. **Pattern —** Toward/opposite: add. Same direction/chase: subtract.
4. **Why —** Relative speed is the rate at which the distance between objects changes.
5. **Check —** If both move same direction at same speed, the gap never changes: relative speed 0.

**Mini-practice:** Cars at 70 and 50 km/h, same direction. Gap closes at?  
**Mini-practice answer:** 20 km/h.

**Remember:** Ask about the gap: is each motion closing it or preserving/opening it?

### TD_R1_03 (`td-r1-03`)

**Student-facing prompt:** Two cyclists start 90 km apart and ride toward each other at 18 km/h and 12 km/h. When do they meet, and how far does each travel?

**Prerequisite TOOL cards:** `td-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The 90-km gap is eaten from both ends.
- **WATCH FOR:** Using 18−12 because the speeds are different.

**Idea / recovery hint:** The 90-km gap is eaten from both ends.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Gap closes at 18+12=30 km/h.
2. **Slow way —** Time=90/30=3 h.
3. **Slow way —** Distances: 18×3=54 km; 12×3=36 km.
4. **Check —** 54+36=90.

**Explanation methods:**

1. **See it** — Colour 18 km from the left and 12 from the right each hour; 30 km disappears.
2. **Say it as a story** — Two students erase the same 90-mark board from opposite ends.
3. **Write it mathematically** — T=90/(18+12)=3; D₁=54, D₂=36.

**Answer:** Meet after 3 h; distances 54 km and 36 km

**Independent check:** Distance ratio 54:36=3:2 equals speed ratio 18:12.

**Common mistake / watch for:** Using 18−12 because the speeds are different.

### TD_R1_04 (`td-r1-04`)

**Student-facing prompt:** A car at 72 km/h chases a bus at 54 km/h. The bus is 90 km ahead. How long until the car catches it?

**Prerequisite TOOL cards:** `td-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Both move forward, so only the extra 18 km each hour closes the gap.
- **WATCH FOR:** Adding 72+54 as if they move toward each other.

**Idea / recovery hint:** Both move forward, so only the extra 18 km each hour closes the gap.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Relative speed=72−54=18 km/h.
2. **Slow way —** Time=gap/relative speed=90/18=5 h.
3. **Check —** Car travels 360 km; bus travels 270 km after start; difference=90.

**Explanation methods:**

1. **See it** — Two arrows point right; trim the shared 54, leaving an 18 arrow.
2. **Say it as a story** — The bus earns 54 points each hour but the car earns 72; the car gains 18.
3. **Write it mathematically** — T=90/(72−54)=5 h.

**Answer:** 5 hours

**Independent check:** Their positions become equal after the faster car gains 90 km.

**Common mistake / watch for:** Adding 72+54 as if they move toward each other.

### BUG-TD1 (`td-bug-a`)

**Student-facing prompt:** At 60 km/h for 30 minutes, distance = 60 × 30 = 1,800 km.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The speed is per hour; the time was left in minutes.
- **WATCH FOR:** Multiplying numbers before matching units.

**Idea / recovery hint:** The speed is per hour; the time was left in minutes.

**Step-by-step board / reveal sequence:**

1. **Fix —** 30 min=0.5 h.
2. **Fix —** Distance=60×0.5=30 km.

**Explanation methods:**

1. **See it** — Use half of a 60-km hour bar.
2. **Say it as a story** — Half a salary period earns half the salary, not 30 salaries.
3. **Write it mathematically** — 60 km/h×(30/60)h=30 km.

**Answer:** Flawed; 30 km

**Independent check:** Half an hour at 60 km per hour must be half of 60.

**Common mistake / watch for:** Multiplying numbers before matching units.

### Build the speed rule (`key-td`)

**Flashcards:**
- **Front:** Core relationship  
  **Back:** Distance = speed × time.
- **Front:** Opposite directions  
  **Back:** Relative speed = sum.
- **Front:** Same direction  
  **Back:** Relative speed = difference.

**Step-by-step board / reveal sequence:**

1. Distance is the total built by speed over time; match units first, then use relative speed to track how a gap changes.

## Round 1 · Boats & Streams

*Foundations · 30 minutes*

### Still-water speed and stream speed (`b-t1`)

**Student-facing prompt:** Why are downstream and upstream b+s and b−s?

**Visual:** Boat moving with and against stream

**Animated explainer scenes:**
1. Boat engine alone: b=8 km/h.
2. River alone carries everything: s=2 km/h.
3. Same direction: 8+2=10 downstream.
4. Opposite direction: 8−2=6 upstream.
5. Add the two observed speeds: D+U=2b.
6. Subtract them: D−U=2s.

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** b = boat speed relative to still water; s = current speed relative to the bank.
2. **Try small —** Boat 8, stream 2 → with current 10; against current 6.
3. **Slow way —** Direction | Boat arrow | Stream arrow | Bank sees | 
Downstream | +b | +s | b+s | 
Upstream | +b | −s | b−s |
4. **Pattern —** D=b+s and U=b−s.
5. **Why —** Velocities in the same line add with direction signs.
6. **Pattern —** b=(D+U)/2; s=(D−U)/2.

**Mini-practice:** D=15 and U=9. Find b and s.  
**Mini-practice answer:** b=(15+9)/2=12; s=(15−9)/2=3 km/h.

**Remember:** Downstream helps: b+s. Upstream fights: b−s. Average gives boat; half-difference gives stream.

### B_R1_01 (`b-r1-01`)

**Student-facing prompt:** A boat travels at 15 km/h downstream and 9 km/h upstream. Find its still-water speed and the stream speed.

**Visual:** Boat moving with and against stream

**Prerequisite TOOL cards:** `b-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The stream is added once and subtracted once; adding the two observations cancels it.
- **WATCH FOR:** Taking 15−9=6 as the stream speed instead of twice the stream.

**Idea / recovery hint:** The stream is added once and subtracted once; adding the two observations cancels it.

**Step-by-step board / reveal sequence:**

1. **Slow way —** D+U=(b+s)+(b−s)=2b=24 → b=12.
2. **Slow way —** D−U=(b+s)−(b−s)=2s=6 → s=3.
3. **Check —** 12+3=15 and 12−3=9.

**Explanation methods:**

1. **See it** — Overlay +s and −s arrows; they cancel when speeds are added.
2. **Say it as a story** — A moving walkway adds 3 one way and steals 3 the other.
3. **Write it mathematically** — b=(15+9)/2=12; s=(15−9)/2=3.

**Answer:** Boat 12 km/h; stream 3 km/h

**Independent check:** Substitute both values into downstream and upstream speeds.

**Common mistake / watch for:** Taking 15−9=6 as the stream speed instead of twice the stream.

### B_R1_02 (`b-r1-02`)

**Student-facing prompt:** A boat's still-water speed is 10 km/h and the stream is 2 km/h. It travels 36 km downstream and returns 36 km upstream. Find the total time.

**Prerequisite TOOL cards:** `b-t1`, `td-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The distances are equal, but the speeds and times are not.
- **WATCH FOR:** Using 10 km/h for both legs or averaging the two times before adding.

**Idea / recovery hint:** The distances are equal, but the speeds and times are not.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Downstream speed=10+2=12 → time=36/12=3 h.
2. **Slow way —** Upstream speed=10−2=8 → time=36/8=4.5 h.
3. **Slow way —** Total=3+4.5=7.5 h=7 h 30 min.
4. **Check —** 12×3=36 and 8×4.5=36.

**Explanation methods:**

1. **See it** — Two equal 36-km bars: the slower upstream bar needs more time boxes.
2. **Say it as a story** — A moving walkway makes the return trip feel longer even though the corridor is equal.
3. **Write it mathematically** — T=36/(10+2)+36/(10−2)=3+4.5=7.5 h.

**Answer:** 7 h 30 min

**Independent check:** Compute each leg independently and verify 36 km.

**Common mistake / watch for:** Using 10 km/h for both legs or averaging the two times before adding.

### BUG-B1 (`b-bug-a`)

**Student-facing prompt:** Downstream is slower because the boat must push through more water, so use b−s downstream and b+s upstream.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Ignore the labels for a second; look at the direction of the current arrow.
- **WATCH FOR:** Memorising words without drawing arrows.

**Idea / recovery hint:** Ignore the labels for a second; look at the direction of the current arrow.

**Step-by-step board / reveal sequence:**

1. **Fix —** Downstream means current and boat point the same way → add.
2. **Fix —** Upstream means they oppose → subtract.

**Explanation methods:**

1. **See it** — Same-direction arrows join; opposite arrows cancel partly.
2. **Say it as a story** — An airport travelator helps when you walk with it.
3. **Write it mathematically** — Signed velocities: +b+(+s)=b+s; +b+(−s)=b−s.

**Answer:** Flawed; downstream b+s, upstream b−s

**Independent check:** Downstream must be faster than still water; upstream must be slower.

**Common mistake / watch for:** Memorising words without drawing arrows.

### Two arrows, one rule (`key-b`)

**Flashcards:**
- **Front:** Downstream  
  **Back:** b+s: stream helps.
- **Front:** Upstream  
  **Back:** b−s: stream fights.
- **Front:** Recover b and s  
  **Back:** b=(D+U)/2; s=(D−U)/2.

**Step-by-step board / reveal sequence:**

1. Boats are relative speed on water: draw the current arrow, add when it helps, subtract when it fights.

## Round 1 · Permutations, Combinations & Probability

*Foundations · 60 minutes*

### Slots, multiplication rule and factorial (`pc-t1`)

**Student-facing prompt:** Why do choices multiply instead of add?

**Visual:** Slot diagram for counting arrangements

**Animated explainer scenes:**
1. Choose a shirt: 3 choices.
2. For each shirt, choose pants: 4 choices.
3. That makes 3 rows of 4 = 12 outfits.
4. Then 2 shoe choices double every outfit: 24.
5. Independent stages multiply: 3×4×2.

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** A slot is one decision position. Count choices available at each slot.
2. **Try small —** 2 shirts ×3 pants: draw two rows, each with three pants → 6 outfits.
3. **Slow way —** Slot | shirt | pants | shoes | 
Choices | 3 | 4 | 2 |
4. **Pattern —** Complete outcomes=3×4×2=24 because every choice in one stage pairs with every choice in the next.
5. **Why —** Addition counts either/or groups; multiplication counts and-then stages.
6. **Pattern —** n! means n×(n−1)×…×1. It counts arranging n distinct items.

**Mini-practice:** 4 books arranged on a shelf?  
**Mini-practice answer:** 4×3×2×1=4!=24.

**Remember:** For sequential slots, write the choices above each slot and multiply.

### PCP_R1_01 (`pc-r1-01`)

**Student-facing prompt:** A student has 3 shirts, 4 trousers and 2 pairs of shoes. How many complete outfits can be made?

**Prerequisite TOOL cards:** `pc-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** An outfit needs one choice from every category: shirt AND trousers AND shoes.
- **WATCH FOR:** 3+4+2=9 counts individual items, not complete outfits.

**Idea / recovery hint:** An outfit needs one choice from every category: shirt AND trousers AND shoes.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Shirt slot:3 choices; trouser slot:4; shoe slot:2.
2. **Pattern —** 3×4×2=24.
3. **Check —** For each of 3 shirts there are 8 trouser-shoe pairs → 3×8=24.

**Explanation methods:**

1. **See it** — Draw a 3-by-4 grid; each cell has 2 shoe choices → 24.
2. **Say it as a story** — A meal needs starter AND main AND drink; stages multiply.
3. **Write it mathematically** — 3×4×2=24 by the multiplication principle.

**Answer:** 24 outfits

**Independent check:** Tree count gives 3 branches, each with 4×2=8 leaves.

**Common mistake / watch for:** 3+4+2=9 counts individual items, not complete outfits.

### PCP_R1_02 (`pc-r1-02`)

**Student-facing prompt:** In how many orders can 5 different books be placed on a shelf?

**Visual:** Slot diagram for counting arrangements

**Prerequisite TOOL cards:** `pc-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** After one book is placed, one fewer remains for the next slot.
- **WATCH FOR:** 5×5×5×5×5 allows the same book to occupy many slots.

**Idea / recovery hint:** After one book is placed, one fewer remains for the next slot.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Slots have 5, then 4, then 3, then 2, then 1 choices.
2. **Pattern —** 5×4×3×2×1=5!=120.
3. **Check —** Choose first book in 5 ways; remaining four can be arranged in 4!=24 ways → 5×24=120.

**Explanation methods:**

1. **See it** — Five boxes labelled 5,4,3,2,1 choices.
2. **Say it as a story** — Five students enter a line; every occupied place removes one student.
3. **Write it mathematically** — 5!=120 arrangements of 5 distinct objects.

**Answer:** 120 orders

**Independent check:** Recursive count 5×4! confirms 120.

**Common mistake / watch for:** 5×5×5×5×5 allows the same book to occupy many slots.

### Permutation or combination? Ask whether order changes identity (`pc-t2`)

**Student-facing prompt:** Why do arrangements use nPr but groups use nCr?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Permutation: roles/positions make order matter. Combination: only membership matters.
2. **Try small —** From A,B,C choose 2. Ordered: AB,AC,BA,BC,CA,CB=6. Unordered groups: AB,AC,BC=3.
3. **Slow way —** nPr=n!/(n−r)! fills r ordered slots. Each r-person group is counted r! times by nPr, so divide by r!: nCr=n!/[r!(n−r)!].
4. **Pattern —** Captain and vice-captain → permutation. Two committee members → combination.
5. **Why —** Division by r! removes the internal reorderings that do not create a new group.
6. **Check —** nCr=nC(n−r): choosing who enters equals choosing who stays out.

**Mini-practice:** Choose captain and vice-captain from 8? Choose 2 delegates?  
**Mini-practice answer:** Roles: 8P2=56. Delegates: 8C2=28.

**Remember:** If swapping selected people changes the outcome, use permutation; if not, use combination.

### PCP_R1_03 (`pc-r1-03`)

**Student-facing prompt:** From 8 students, choose a captain and a vice-captain. How many choices are possible?

**Prerequisite TOOL cards:** `pc-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The two roles are different; swapping the same students creates a new result.
- **WATCH FOR:** Using 8C2=28 and ignoring the distinct roles.

**Idea / recovery hint:** The two roles are different; swapping the same students creates a new result.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Captain:8 choices.
2. **Slow way —** Vice-captain:7 remaining choices.
3. **Pattern —** 8×7=8P2=56.
4. **Check —** There are 8C2=28 pairs and each pair has 2 role assignments →56.

**Explanation methods:**

1. **See it** — Two labelled chairs C and VC: 8 choices then 7.
2. **Say it as a story** — A captain badge and vice badge make AB different from BA.
3. **Write it mathematically** — 8P2=8!/(8−2)!=8×7=56.

**Answer:** 56

**Independent check:** 28 unordered pairs ×2 role orders.

**Common mistake / watch for:** Using 8C2=28 and ignoring the distinct roles.

### PCP_R1_04 (`pc-r1-04`)

**Student-facing prompt:** From 8 students, choose a 3-member committee with no special roles. How many committees are possible?

**Prerequisite TOOL cards:** `pc-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** A,B,C is the same committee no matter who is named first.
- **WATCH FOR:** Answering 336, which counts six name-orders per committee.

**Idea / recovery hint:** A,B,C is the same committee no matter who is named first.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Ordered selection=8×7×6=336.
2. **Slow way —** Each group of 3 was counted 3!=6 times.
3. **Pattern —** 336/6=56=8C3.
4. **Check —** 8C3=8×7×6/(3×2×1)=56.

**Explanation methods:**

1. **See it** — Circle a group of three; rewriting their names does not draw a new circle.
2. **Say it as a story** — A committee photo remains the same group when students swap places.
3. **Write it mathematically** — 8C3=8!/(3!5!)=56.

**Answer:** 56 committees

**Independent check:** Direct combination formula and overcount division agree.

**Common mistake / watch for:** Answering 336, which counts six name-orders per committee.

### Probability is wanted outcomes over equally likely total outcomes (`pr-t1`)

**Student-facing prompt:** Why is probability a fraction?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** An outcome is one complete result. A sample space lists all possible outcomes.
2. **Try small —** Fair coin: {H,T}. Wanted H:1 outcome out of 2 →1/2.
3. **Slow way —** Two coins: HH,HT,TH,TT. Exactly one H: HT,TH →2/4=1/2.
4. **Pattern —** P(event)=favourable outcomes/total equally likely outcomes.
5. **Why —** The denominator splits certainty into equal shares; favourable cases collect the wanted shares.
6. **Check —** 0≤P≤1; impossible=0, certain=1.

**Mini-practice:** Fair die shows a prime?  
**Mini-practice answer:** Prime faces 2,3,5 →3/6=1/2.

**Remember:** Build the complete equally likely sample space before counting the favourable cases.

### PROB_R1_01 (`pr-r1-01`)

**Student-facing prompt:** Two fair coins are tossed. What is the probability of getting exactly one head?

**Prerequisite TOOL cards:** `pr-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Write complete outcomes; HT and TH are different sequences.
- **WATCH FOR:** Counting HT and TH as one because both contain one head.

**Idea / recovery hint:** Write complete outcomes; HT and TH are different sequences.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Sample space: HH, HT, TH, TT →4 outcomes.
2. **Slow way —** Exactly one H: HT, TH →2 outcomes.
3. **Pattern —** P=2/4=1/2.
4. **Check —** Exactly zero, one, or two heads have probabilities 1/4,2/4,1/4; sum=1.

**Explanation methods:**

1. **See it** — Use a two-level tree with H/T branches: four leaves, two highlighted.
2. **Say it as a story** — Two ordered seats: H then T differs from T then H.
3. **Write it mathematically** — P=2 favourable/4 total=1/2.

**Answer:** 1/2

**Independent check:** Binomial symmetry: one head is the middle two of four equally likely paths.

**Common mistake / watch for:** Counting HT and TH as one because both contain one head.

### PROB_R1_02 (`pr-r1-02`)

**Student-facing prompt:** A fair die is rolled once. What is the probability of getting a prime number?

**Prerequisite TOOL cards:** `pr-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** First list die faces; then identify primes among them.
- **WATCH FOR:** Including 1 as prime and answering 4/6.

**Idea / recovery hint:** First list die faces; then identify primes among them.

**Step-by-step board / reveal sequence:**

1. **Decode —** Faces={1,2,3,4,5,6}.
2. **Slow way —** Prime faces are 2,3,5. (1 is not prime.)
3. **Pattern —** P=3/6=1/2.
4. **Check —** Non-prime faces 1,4,6 also number 3 → complement 1/2.

**Explanation methods:**

1. **See it** — Circle 2,3,5 on a six-face strip.
2. **Say it as a story** — A prime has exactly two positive divisors; 1 has only one.
3. **Write it mathematically** — P=|{2,3,5}|/6=3/6=1/2.

**Answer:** 1/2

**Independent check:** P(prime)+P(not prime)=1.

**Common mistake / watch for:** Including 1 as prime and answering 4/6.

### BUG-PCP1 (`pc-bug-a`)

**Student-facing prompt:** A 3-member committee from 8 students can be formed in 8P3 = 336 ways.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Would changing the order in which the same three names are spoken create a new committee?
- **WATCH FOR:** Using permutation whenever the question says ‘choose’.

**Idea / recovery hint:** Would changing the order in which the same three names are spoken create a new committee?

**Step-by-step board / reveal sequence:**

1. **Fix —** 8P3 counts each committee 3!=6 times.
2. **Fix —** 336/6=56=8C3.

**Explanation methods:**

1. **See it** — One circled trio appears six times in an ordered list.
2. **Say it as a story** — A committee has members, not first/second/third places.
3. **Write it mathematically** — 8C3=8P3/3!=336/6=56.

**Answer:** Flawed; 56 committees

**Independent check:** Combination formula gives 56.

**Common mistake / watch for:** Using permutation whenever the question says ‘choose’.

### Count first, chance second (`key-pcp`)

**Flashcards:**
- **Front:** Sequential choices  
  **Back:** Multiply choices across slots.
- **Front:** Order matters?  
  **Back:** Yes → nPr. No → nCr.
- **Front:** Probability  
  **Back:** Favourable ÷ total equally likely outcomes.

**Step-by-step board / reveal sequence:**

1. Count the complete outcomes without double-counting; probability is the favourable share of that verified total.

## Round 2 · Pipes

*Multi-condition depth · 15 minutes*

### Staged pipe problems: freeze the tank at every switch (`p-t2`)

**Student-facing prompt:** What changes when a pipe closes partway through?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** A stage is a time interval during which the open pipes do not change.
2. **Try small —** Net 5 parts/h for 2 h → stage adds 10 parts. Then freeze that level.
3. **Slow way —** For each stage: net rate × stage time = change. New level = old level + change.
4. **Pattern —** Never restart the tank when a tap closes; carry the remaining capacity.
5. **Why —** Water already stored does not disappear merely because the set of open pipes changes.
6. **Check —** Add all stage changes; they must equal one full capacity.

**Mini-practice:** Capacity 24. A=3/h and B=2/h for 4 h, then A alone. Total time?  
**Mini-practice answer:** First 4 h add 20; 4 left; A needs 4/3 h → total 5⅓ h.

**Remember:** Switch point = freeze level, recompute net rate, carry the remainder.

### P_R2_01 (`p-r2-01`)

**Student-facing prompt:** A fills a tank in 12 h and B in 18 h. Both run for 4 h; then B is closed. How long from the start until the tank is full?

**Prerequisite TOOL cards:** `p-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Compute the fraction filled in the first stage, then let A fill only the remainder.
- **WATCH FOR:** Using A+B for the entire job or restarting from empty after B closes.

**Idea / recovery hint:** Compute the fraction filled in the first stage, then let A fill only the remainder.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Capacity 36: A=3/h, B=2/h.
2. **Slow way —** First 4 h:5×4=20 parts filled.
3. **Slow way —** Remaining=36−20=16 parts.
4. **Slow way —** A alone needs16/3 h=5 h 20 min.
5. **Slow way —** Total=4 h+5 h20=9 h20 min.
6. **Check —** A works 9⅓ h→28 parts; B works4 h→8; total36.

**Explanation methods:**

1. **See it** — A 36-cell tank reaches cell 20, then only A shades the final 16.
2. **Say it as a story** — Two students solve 20 pages, one leaves; the other does not restart the book.
3. **Write it mathematically** — 4(1/12+1/18)+(T−4)(1/12)=1 → T=28/3 h.

**Answer:** 9 hours 20 minutes

**Independent check:** Worker contribution route totals all 36 parts.

**Common mistake / watch for:** Using A+B for the entire job or restarting from empty after B closes.

### P_R2_02 (`p-r2-02`)

**Student-facing prompt:** A fills in 8 h, B in 12 h and a leak empties in 24 h. All three run for 2 h; then the leak is closed. Find total filling time.

**Prerequisite TOOL cards:** `p-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Stage 1 has a negative rate; stage 2 does not.
- **WATCH FOR:** Leaving the leak active in stage 2.

**Idea / recovery hint:** Stage 1 has a negative rate; stage 2 does not.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Capacity24: A=3, B=2, leak=−1 → net4/h.
2. **Slow way —** First2 h fill8 parts;16 remain.
3. **Slow way —** After leak closes, A+B=5/h; time=16/5=3.2 h=3 h12 min.
4. **Slow way —** Total=5 h12 min.
5. **Check —** A contributes15.6, B10.4, leak removes2 →24.

**Explanation methods:**

1. **See it** — Erase 1 of every 6 stage-1 parts, then stop erasing after hour 2.
2. **Say it as a story** — A fee applies for the first two hours only; later earnings are untouched.
3. **Write it mathematically** — 2(1/8+1/12−1/24)+(T−2)(1/8+1/12)=1 → T=26/5 h.

**Answer:** 5 hours 12 minutes

**Independent check:** Contributions using 5.2 h for A/B and 2 h for leak sum to 24.

**Common mistake / watch for:** Leaving the leak active in stage 2.

### BUG-P2 (`p-bug-b`)

**Student-facing prompt:** After A and B run for 4 hours, B closes. Now A fills the tank in its normal 12 hours, so total time is 4+12=16 hours.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** What happened to the water already in the tank?
- **WATCH FOR:** Resetting the tank at a switch.

**Idea / recovery hint:** What happened to the water already in the tank?

**Step-by-step board / reveal sequence:**

1. **Fix —** The first 4 h already filled 20/36.
2. **Fix —** A fills only the remaining16/36, taking16/3 h; total28/3 h.

**Explanation methods:**

1. **See it** — Keep the shaded 20 cells after B leaves.
2. **Say it as a story** — A teammate leaving does not delete completed work.
3. **Write it mathematically** — Carry remainder: 1−4(1/12+1/18)=4/9.

**Answer:** Flawed; 9 h 20 min

**Independent check:** Both workers' contributions total exactly one tank.

**Common mistake / watch for:** Resetting the tank at a switch.

## Round 2 · Time & Distance

*Trains and average speed · 30 minutes*

### Trains: distance is the length that must clear (`td-t4`)

**Student-facing prompt:** Why does a train crossing a platform travel train length + platform length?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Try small —** A 2-m stick crossing a point: its front must move 2 m before the tail reaches the point.
2. **Slow way —** Pole/person: distance=train length. Platform/bridge: from front entering to tail leaving, front travels train length+platform length.
3. **Pattern —** Two trains: add both train lengths; use relative speed.
4. **Why —** ‘Crossed’ means the rear end clears the far boundary, not merely the engine reaching it.
5. **Check —** Use metres and seconds together.

**Mini-practice:** 180-m train at 54 km/h crosses a pole in?  
**Mini-practice answer:** 54 km/h=15 m/s; 180/15=12 s.

**Remember:** Crossing distance = all lengths that must pass; speed = relative speed in matching units.

### TD_R2_01 (`td-r2-01`)

**Student-facing prompt:** A 180-m train moves at 54 km/h. Find the time to cross (a) a pole and (b) a 270-m platform.

**Prerequisite TOOL cards:** `td-t2`, `td-t4`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** A pole has no length; a platform adds its length to the train's.
- **WATCH FOR:** Using 270 m only for the platform case.

**Idea / recovery hint:** A pole has no length; a platform adds its length to the train's.

**Step-by-step board / reveal sequence:**

1. **Decode —** 54 km/h=15 m/s.
2. **Slow way —** (a) Pole distance=180 m → time=180/15=12 s.
3. **Slow way —** (b) Platform distance=180+270=450 m → time=450/15=30 s.
4. **Check —** In30 s at15 m/s the engine moves450 m, allowing the 180-m tail to clear a270-m platform.

**Explanation methods:**

1. **See it** — Animate front entering and tail leaving; the front covers 180+270.
2. **Say it as a story** — A long scarf must move its own length past the doorway after its front crosses.
3. **Write it mathematically** — t=L/v for pole; t=(L+P)/v for platform.

**Answer:** (a) 12 s; (b) 30 s

**Independent check:** Distance=speed×time gives 180 m and 450 m.

**Common mistake / watch for:** Using 270 m only for the platform case.

### TD_R2_02 (`td-r2-02`)

**Student-facing prompt:** Two trains 120 m and 180 m long move in opposite directions at 54 km/h and 36 km/h. How many seconds to cross completely?

**Prerequisite TOOL cards:** `td-t2`, `td-t3`, `td-t4`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Add lengths because both trains must clear; add speeds because they approach.
- **WATCH FOR:** Using only one train's length or subtracting opposite speeds.

**Idea / recovery hint:** Add lengths because both trains must clear; add speeds because they approach.

**Step-by-step board / reveal sequence:**

1. **Decode —** Lengths total=300 m.
2. **Decode —** Speeds:54→15 m/s;36→10 m/s.
3. **Slow way —** Relative speed=15+10=25 m/s.
4. **Slow way —** Time=300/25=12 s.
5. **Check —** In12 s trains move180 m and120 m; together300 m.

**Explanation methods:**

1. **See it** — Two moving rectangles must slide by a total of 120+180 m.
2. **Say it as a story** — Two zippers close from opposite ends; both motions reduce the overlap distance.
3. **Write it mathematically** — t=(L₁+L₂)/(v₁+v₂)=300/25=12 s.

**Answer:** 12 seconds

**Independent check:** Individual distances in 12 s add to the combined lengths.

**Common mistake / watch for:** Using only one train's length or subtracting opposite speeds.

### Average speed is total distance ÷ total time (`td-t5`)

**Student-facing prompt:** Why is the average of 60 and 40 not always 50?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Average speed is not ‘average of speed labels’; it is one constant speed that reproduces the same total distance in the same total time.
2. **Try small —** Equal 120-km legs: at60 takes2 h; at40 takes3 h. Total240 km/5 h=48 km/h.
3. **Slow way —** Leg | Distance | Speed | Time | 
Out | 120 | 60 | 2 | 
Back | 120 | 40 | 3 | 
Total | 240 | — | 5 |
4. **Pattern —** For equal distances at speeds a,b: average=2ab/(a+b).
5. **Why —** The slower leg consumes more time, so it pulls the time-weighted average down.
6. **Check —** Average must lie between40 and60 and be closer to40.

**Mini-practice:** Equal distances at30 and60 km/h: average?  
**Mini-practice answer:** 2×30×60/90=40 km/h.

**Remember:** Always use total distance ÷ total time; shortcuts only after the totals are understood.

### TD_R2_03 (`td-r2-03`)

**Student-facing prompt:** A student travels the same distance to college at 60 km/h and returns at 40 km/h. Find the average speed for the whole journey.

**Prerequisite TOOL cards:** `td-t5`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Choose a friendly equal distance, because the actual distance cancels.
- **WATCH FOR:** (60+40)/2=50 ignores the extra time at 40.

**Idea / recovery hint:** Choose a friendly equal distance, because the actual distance cancels.

**Step-by-step board / reveal sequence:**

1. **Try small —** Choose120 km each way.
2. **Slow way —** Out time=120/60=2 h; return=120/40=3 h.
3. **Slow way —** Total distance240; total time5 → average48 km/h.
4. **Check —** Formula2ab/(a+b)=4800/100=48.

**Explanation methods:**

1. **See it** — Two equal road bars but the 40-km/h bar has three time blocks, not two.
2. **Say it as a story** — A slow return holds you for longer, so it has more influence.
3. **Write it mathematically** — v̄=(2d)/(d/60+d/40)=48 km/h.

**Answer:** 48 km/h

**Independent check:** Both total-route method and equal-distance shortcut agree.

**Common mistake / watch for:** (60+40)/2=50 ignores the extra time at 40.

### BUG-TD2 (`td-bug-b`)

**Student-facing prompt:** The outward and return speeds are 60 and 40 km/h, so average speed=(60+40)/2=50 km/h.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** An arithmetic mean works only when the times at each speed are equal, not when the distances are equal.
- **WATCH FOR:** Averaging speed labels without checking the weights.

**Idea / recovery hint:** An arithmetic mean works only when the times at each speed are equal, not when the distances are equal.

**Step-by-step board / reveal sequence:**

1. **Fix —** Choose equal distance120 km each way.
2. **Fix —** Times2 h and3 h; average240/5=48 km/h.

**Explanation methods:**

1. **See it** — The slower bar occupies more time boxes.
2. **Say it as a story** — A five-hour trip cannot be represented by giving each speed equal influence.
3. **Write it mathematically** — Average=total distance/total time, not (a+b)/2 for equal distances.

**Answer:** Flawed; 48 km/h

**Independent check:** Harmonic-mean shortcut confirms 48.

**Common mistake / watch for:** Averaging speed labels without checking the weights.

## Round 2 · Boats

*Multi-condition depth · 15 minutes*

### Equal-distance round trips and time ratios (`b-t2`)

**Student-facing prompt:** How can times reveal boat and stream speeds?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** For the same distance, speed and time are inverse: slower speed means more time.
2. **Try small —** 30 km in2 h downstream →15 km/h; same30 in3 h upstream →10 km/h.
3. **Slow way —** Recover b=(15+10)/2=12.5 and s=(15−10)/2=2.5.
4. **Pattern —** For equal distance, tD:tU = U:D (times flip the speed ratio).
5. **Why —** d/v means time; with the same d, larger v gives smaller t.
6. **Check —** b+s and b−s reproduce the observed speeds.

**Mini-practice:** Same distance takes4 h down and6 h up. D:U?  
**Mini-practice answer:** Speeds are inverse → D:U=6:4=3:2.

**Remember:** Same distance → compute d/t or flip the time ratio before recovering b and s.

### B_R2_01 (`b-r2-01`)

**Student-facing prompt:** A boat covers 30 km downstream in 2 h and the same distance upstream in 3 h. Find the boat's still-water speed and stream speed.

**Prerequisite TOOL cards:** `b-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Convert each journey into a bank-observed speed first.
- **WATCH FOR:** Averaging the times instead of the speeds.

**Idea / recovery hint:** Convert each journey into a bank-observed speed first.

**Step-by-step board / reveal sequence:**

1. **Slow way —** D=30/2=15 km/h.
2. **Slow way —** U=30/3=10 km/h.
3. **Slow way —** b=(15+10)/2=12.5 km/h.
4. **Slow way —** s=(15−10)/2=2.5 km/h.
5. **Check —** 12.5±2.5 gives15 and10.

**Explanation methods:**

1. **See it** — Equal 30-km bars: two time blocks down, three up.
2. **Say it as a story** — A moving walkway changes the observed pace; measure each direction first.
3. **Write it mathematically** — D=d/tD=15,U=d/tU=10;b=(D+U)/2,s=(D−U)/2.

**Answer:** Boat 12.5 km/h; stream 2.5 km/h

**Independent check:** Both trip times recompute to2 h and3 h.

**Common mistake / watch for:** Averaging the times instead of the speeds.

### B_R2_02 (`b-r2-02`)

**Student-facing prompt:** A boat moves at 12 km/h in still water and the stream is 4 km/h. Find its average speed over equal distances downstream and upstream.

**Prerequisite TOOL cards:** `b-t2`, `td-t5`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** First get 16 and8; then use total distance ÷ total time.
- **WATCH FOR:** Averaging16 and8 to get12; the upstream leg takes twice as long.

**Idea / recovery hint:** First get 16 and8; then use total distance ÷ total time.

**Step-by-step board / reveal sequence:**

1. **Slow way —** D=12+4=16; U=12−4=8 km/h.
2. **Try small —** Choose16 km each way: times1 h and2 h.
3. **Slow way —** Total32 km/3 h=10⅔ km/h.
4. **Check —** 2DU/(D+U)=256/24=10⅔.

**Explanation methods:**

1. **See it** — Equal river bars take one time block down and two up.
2. **Say it as a story** — The river helps briefly but fights for longer.
3. **Write it mathematically** — v̄=2(16)(8)/(16+8)=32/3 km/h.

**Answer:** 10⅔ km/h

**Independent check:** Total-route and equal-distance shortcut agree.

**Common mistake / watch for:** Averaging16 and8 to get12; the upstream leg takes twice as long.

### BUG-B2 (`b-bug-b`)

**Student-facing prompt:** Equal distances at 16 km/h downstream and 8 km/h upstream have average speed (16+8)/2=12 km/h.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The two speeds do not operate for equal times.
- **WATCH FOR:** Reusing arithmetic mean from equal-time situations.

**Idea / recovery hint:** The two speeds do not operate for equal times.

**Step-by-step board / reveal sequence:**

1. **Fix —** Choose16 km each way:1 h down,2 h up.
2. **Fix —** 32 km/3 h=10⅔ km/h.

**Explanation methods:**

1. **See it** — One speed occupies one clock block; the other occupies two.
2. **Say it as a story** — The difficult upstream leg controls more of the day.
3. **Write it mathematically** — Average=2DU/(D+U), not (D+U)/2.

**Answer:** Flawed; 10⅔ km/h

**Independent check:** Harmonic mean gives the same.

**Common mistake / watch for:** Reusing arithmetic mean from equal-time situations.

## Round 2 · P/C/P

*Multi-condition depth · 30 minutes*

### Repetition, identical objects and restrictions (`pc-t3`)

**Student-facing prompt:** What changes when some choices repeat or a position is restricted?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** First decide: may an item repeat? Are some items indistinguishable? Is a slot restricted?
2. **Try small —** PIN with4 choices in each of3 slots, repetition allowed →4³. Without repetition →4×3×2.
3. **Slow way —** Word LEVEL has5! labelled orders, but swapping the two Ls changes nothing (÷2!) and swapping two Es changes nothing (÷2!).
4. **Pattern —** Identical arrangements=n!/(a!b!…). Restrictions are easiest handled by filling the tightest slot first.
5. **Why —** Divide by the number of invisible swaps; multiply only genuine choices.
6. **Check —** Answer cannot exceed n! for n positions.

**Mini-practice:** Arrangements of NOON?  
**Mini-practice answer:** 4!/(2!2!)=6.

**Remember:** State repetition and identity before multiplying slots; fill restricted slots first.

### PCP_R2_01 (`pc-r2-01`)

**Student-facing prompt:** How many distinct arrangements can be made from the letters of LEVEL?

**Prerequisite TOOL cards:** `pc-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Five positions, but swapping identical Ls or Es does not create a new word.
- **WATCH FOR:** 5!=120 treats identical copies as different.

**Idea / recovery hint:** Five positions, but swapping identical Ls or Es does not create a new word.

**Step-by-step board / reveal sequence:**

1. **Slow way —** If all letters were labelled:5!=120.
2. **Slow way —** Two Ls can swap in2! invisible ways; divide by2.
3. **Slow way —** Two Es also swap in2! invisible ways; divide by2.
4. **Pattern —** 120/(2×2)=30.
5. **Check —** Fix V's position (5 choices); remaining LLEE have4!/(2!2!)=6 →5×6=30.

**Explanation methods:**

1. **See it** — Colour the two Ls alike and see their swap does not change the row.
2. **Say it as a story** — Two identical twins exchanging seats produce the same photograph.
3. **Write it mathematically** — 5!/(2!2!)=30.

**Answer:** 30 distinct arrangements

**Independent check:** Independent ‘place V then arrange LLEE’ route gives30.

**Common mistake / watch for:** 5!=120 treats identical copies as different.

### PCP_R2_02 (`pc-r2-02`)

**Student-facing prompt:** Using digits 1,2,3,4,5 without repetition, how many 4-digit even numbers can be formed?

**Prerequisite TOOL cards:** `pc-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Evenness restricts the last slot to 2 or4; fill that tight slot first.
- **WATCH FOR:** Using5P4=120 and forgetting the even condition.

**Idea / recovery hint:** Evenness restricts the last slot to 2 or4; fill that tight slot first.

**Step-by-step board / reveal sequence:**

1. **Decode —** Units digit:2 choices (2 or4).
2. **Slow way —** After units, thousands has4 choices, hundreds3, tens2.
3. **Pattern —** 2×4×3×2=48.
4. **Check —** For each chosen even last digit, arrange3 of remaining4:4P3=24; twice=48.

**Explanation methods:**

1. **See it** — Highlight the last box; only 2 and4 may enter it.
2. **Say it as a story** — A locked exit gate accepts only even tickets, then the other seats fill normally.
3. **Write it mathematically** — 2×4P3=2×24=48.

**Answer:** 48 numbers

**Independent check:** Case split by last digit gives24+24.

**Common mistake / watch for:** Using5P4=120 and forgetting the even condition.

### PCP_R2_03 (`pc-r2-03`)

**Student-facing prompt:** A committee must contain 2 women from 5 and 2 men from 6. How many committees are possible?

**Prerequisite TOOL cards:** `pc-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Choose the women group AND the men group; multiply the two independent choices.
- **WATCH FOR:** Using11C4, which ignores the required 2-and-2 composition.

**Idea / recovery hint:** Choose the women group AND the men group; multiply the two independent choices.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Women:5C2=10.
2. **Slow way —** Men:6C2=15.
3. **Pattern —** 10×15=150 committees.
4. **Check —** For each of10 women-pairs there are15 men-pairs.

**Explanation methods:**

1. **See it** — Make a 10-row by15-column grid of pair choices.
2. **Say it as a story** — Choose two ingredients from one basket and two from another.
3. **Write it mathematically** — 5C2×6C2=10×15=150.

**Answer:** 150 committees

**Independent check:** Product rule over two independent combination stages.

**Common mistake / watch for:** Using11C4, which ignores the required 2-and-2 composition.

### Without replacement and the complement (`pr-t2`)

**Student-facing prompt:** How do probabilities change after an item is removed?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Without replacement, both the total and possibly favourable count shrink after the first draw.
2. **Try small —** Bag3 red,1 blue. P(two red)=3/4×2/3=1/2.
3. **Slow way —** Counting route: favourable pairs3C2=3; total pairs4C2=6 →1/2.
4. **Pattern —** Sequential probabilities multiply along one path. Alternative disjoint paths add.
5. **Why —** Second probability is conditional on what the first draw changed.
6. **Pattern —** ‘At least one’ is often 1−P(none).

**Mini-practice:** P(at least one 6 in two die rolls)?  
**Mini-practice answer:** 1−(5/6)²=11/36.

**Remember:** Without replacement, update the bag; for ‘at least one’, test the complement.

### PROB_R2_01 (`pr-r2-01`)

**Student-facing prompt:** A bag has 5 red and 3 blue balls. Two are drawn without replacement. Find the probability that both are red.

**Prerequisite TOOL cards:** `pr-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** After one red is removed, there are 4 red among 7 total.
- **WATCH FOR:** 5/8×5/8 assumes replacement.

**Idea / recovery hint:** After one red is removed, there are 4 red among 7 total.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Sequential:5/8×4/7=20/56=5/14.
2. **Check —** Counting: favourable5C2=10; total8C2=28 →10/28=5/14.
3. **Why —** Both routes count the same unordered pairs with equal likelihood.

**Explanation methods:**

1. **See it** — Cross out one red and one total after the first draw.
2. **Say it as a story** — The bag remembers the first draw because the ball is not returned.
3. **Write it mathematically** — P=5/8·4/7=5/14=5C2/8C2.

**Answer:** 5/14

**Independent check:** Combination and sequential routes agree.

**Common mistake / watch for:** 5/8×5/8 assumes replacement.

### BUG-PROB (`pr-bug-a`)

**Student-facing prompt:** For two dice, the total possible sums are 2 through 12, so there are 11 equally likely outcomes.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Are all sums equally easy to make?
- **WATCH FOR:** Using outcome labels instead of equally likely outcomes.

**Idea / recovery hint:** Are all sums equally easy to make?

**Step-by-step board / reveal sequence:**

1. **Fix —** Complete outcomes are ordered pairs (1,1)…(6,6):36 equally likely.
2. **Fix —** Sums are labels with unequal counts: sum7 has6 ways; sum2 has1.

**Explanation methods:**

1. **See it** — A 6×6 grid has36 cells; diagonals of equal sum have different lengths.
2. **Say it as a story** — Two students each choose1–6; the pair of choices is the full outcome.
3. **Write it mathematically** — |S|=6×6=36; sums are not equiprobable.

**Answer:** Flawed; sample space has 36 equally likely ordered pairs

**Independent check:** 6 choices on die1×6 on die2=36.

**Common mistake / watch for:** Using outcome labels instead of equally likely outcomes.

## Round 3 · Pipes

*Flex / advanced · 10 minutes live route*

### P_R3_01 (`p-r3-01`)

**Student-facing prompt:** A fills a tank in 6 h. A leak empties it in 8 h. They follow a repeating cycle: A alone for 1 h, then A and leak together for 1 h. Starting empty, when is the tank full?

**Prerequisite TOOL cards:** `p-t1`, `p-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Compute one 2-hour cycle, then handle the leftover carefully.
- **WATCH FOR:** Dividing1 by the average cycle rate and ignoring which action occurs next.

**Idea / recovery hint:** Compute one 2-hour cycle, then handle the leftover carefully.

**Step-by-step board / reveal sequence:**

1. **Slow way —** A-alone hour adds1/6. Together hour adds1/6−1/8=1/24.
2. **Slow way —** One cycle adds1/6+1/24=5/24 in2 h.
3. **Slow way —** Four cycles add20/24=5/6 in8 h.
4. **Slow way —** Next is A-alone; remaining1/6 takes1 h.
5. **Check —** Total9 h. A runs9 h→1.5 tanks; leak runs4 h→0.5 tank; net1.

**Explanation methods:**

1. **See it** — Mark 5/24 per two-cell cycle, then the final A-only cell.
2. **Say it as a story** — A worker and a thief follow a timetable; after four rounds only the worker acts.
3. **Write it mathematically** — 4(1/6+1/24)+1/6=1; time=4·2+1=9 h.

**Answer:** 9 hours

**Independent check:** Total contribution route gives exactly one tank.

**Common mistake / watch for:** Dividing1 by the average cycle rate and ignoring which action occurs next.

## Round 3 · Time & Distance

*Flex / advanced · 20 minutes live route*

### TD_R3_01 (`td-r3-01`)

**Student-facing prompt:** At 40 km/h a student reaches college 15 min late; at 50 km/h the student reaches 9 min early. Find the distance and the scheduled travel time.

**Prerequisite TOOL cards:** `td-t1`, `d2-units`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The two actual travel times differ by 15+9=24 minutes for the same distance.
- **WATCH FOR:** Subtracting 15−9 instead of adding because one is late and one early.

**Idea / recovery hint:** The two actual travel times differ by 15+9=24 minutes for the same distance.

**Step-by-step board / reveal sequence:**

1. **Decode —** Time difference=24 min=0.4 h.
2. **Slow way —** d/40−d/50=0.4.
3. **Slow way —** d(1/40−1/50)=d/200=0.4 → d=80 km.
4. **Slow way —** At40: time2 h, which is15 min late → scheduled time1 h45 min.
5. **Check —** At50:80/50=1.6 h=1 h36 min, exactly9 min early.

**Explanation methods:**

1. **See it** — Place scheduled time between the two arrivals: 15 min on one side,9 on the other.
2. **Say it as a story** — Two routes straddle the appointment; the full gap is both deviations combined.
3. **Write it mathematically** — d/40−d/50=24/60 → d=80; schedule=2−1/4=7/4 h.

**Answer:** Distance 80 km; scheduled time 1 h 45 min

**Independent check:** Both speed scenarios differ from the scheduled time by the stated margins.

**Common mistake / watch for:** Subtracting 15−9 instead of adding because one is late and one early.

### TD_R3_02 (`td-r3-02`)

**Student-facing prompt:** Two runners complete a 400-m lap in 50 s and 80 s. Starting together in the same direction, after how many seconds will the faster runner first lap the slower?

**Prerequisite TOOL cards:** `td-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** To lap once, the faster runner must gain one full 400-m gap.
- **WATCH FOR:** Using LCM(50,80)=400 s, which finds both together at the start line, not first lapping.

**Idea / recovery hint:** To lap once, the faster runner must gain one full 400-m gap.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Speeds:400/50=8 m/s and400/80=5 m/s.
2. **Slow way —** Relative speed=8−5=3 m/s.
3. **Slow way —** Time to gain400 m=400/3=133⅓ s.
4. **Check —** Fast distance1066⅔ m; slow666⅔ m; difference400 m.

**Explanation methods:**

1. **See it** — Unroll the circular track; lapping means closing a400-m lead.
2. **Say it as a story** — The faster runner earns3 extra metres every second until collecting400.
3. **Write it mathematically** — t=lap/(vF−vS)=400/(8−5)=400/3 s.

**Answer:** 133⅓ seconds (2 min 13⅓ s)

**Independent check:** Distance difference after that time is one lap.

**Common mistake / watch for:** Using LCM(50,80)=400 s, which finds both together at the start line, not first lapping.

## Round 3 · Boats

*Flex / advanced · 10 minutes live route*

### B_R3_01 (`b-r3-01`)

**Student-facing prompt:** A boat covers 48 km downstream in 3 h and 36 km upstream in 3 h. Find the still-water speed, stream speed, and time to cover 70 km in still water.

**Prerequisite TOOL cards:** `b-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Equal times do not mean equal speeds; compute each speed from its own distance.
- **WATCH FOR:** Averaging distances first; distance is not speed.

**Idea / recovery hint:** Equal times do not mean equal speeds; compute each speed from its own distance.

**Step-by-step board / reveal sequence:**

1. **Slow way —** D=48/3=16 km/h; U=36/3=12 km/h.
2. **Slow way —** b=(16+12)/2=14; s=(16−12)/2=2.
3. **Slow way —** Still-water time for70 km=70/14=5 h.
4. **Check —** 14±2 gives16 and12;14×5=70.

**Explanation methods:**

1. **See it** — Two 3-hour bars cover48 and36, so each hour bars are16 and12.
2. **Say it as a story** — The river adds2 each downstream hour and removes2 upstream.
3. **Write it mathematically** — D=16,U=12;b=14,s=2;70/b=5 h.

**Answer:** Boat 14 km/h; stream 2 km/h; 5 hours

**Independent check:** All three requested quantities reproduce the givens.

**Common mistake / watch for:** Averaging distances first; distance is not speed.

## Round 3 · P/C/P

*Flex / advanced · 20 minutes live route*

### Gap method, circles and complements (`pc-t4`)

**Student-facing prompt:** How do we turn a restriction into available slots?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Try small —** Arrange4 boys first: B _ B _ B _ B creates5 gaps including ends.
2. **Slow way —** To keep3 girls apart, choose3 of the5 gaps, then arrange the3 girls.
3. **Pattern —** No two together → arrange separators, choose gaps, arrange inserted items.
4. **Pattern —** Circular arrangements: fix one person to remove rotations; arrange the rest →(n−1)!
5. **Pattern —** ‘At least one’ →1−none, when none is easier to count.
6. **Why —** Restrictions change the sample space; the method encodes them before counting.

**Mini-practice:** 4 boys and2 girls, no girls adjacent?  
**Mini-practice answer:** 4!×5C2×2!=24×10×2=480.

**Remember:** Build the unrestricted structure that makes the restriction visible, then fill valid slots.

### PCP_R3_01 (`pc-r3-01`)

**Student-facing prompt:** Four boys and three girls sit in a row. In how many arrangements are no two girls adjacent?

**Prerequisite TOOL cards:** `pc-t4`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Arrange boys as separators first; their row creates five gaps.
- **WATCH FOR:** Using7!−3! and subtracting an unrelated count.

**Idea / recovery hint:** Arrange boys as separators first; their row creates five gaps.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Arrange4 boys:4!=24.
2. **Visual —** Gaps:_ B _ B _ B _ B _ →5 gaps.
3. **Slow way —** Choose3 gaps for girls:5C3=10.
4. **Slow way —** Arrange3 distinct girls:3!=6.
5. **Pattern —** Total24×10×6=1,440.
6. **Check —** Choose empty2 gaps instead:5C2=10, same result.

**Explanation methods:**

1. **See it** — Place boys as fence posts; girls occupy separate gaps.
2. **Say it as a story** — Park cars in different bays so no two special cars touch.
3. **Write it mathematically** — 4!·5C3·3!=24·10·6=1440.

**Answer:** 1,440 arrangements

**Independent check:** Gap choice symmetry confirms the combination count.

**Common mistake / watch for:** Using7!−3! and subtracting an unrelated count.

### PROB_R3_01 (`pr-r3-01`)

**Student-facing prompt:** Two fair dice are rolled. What is the probability of getting at least one 6?

**Prerequisite TOOL cards:** `pr-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** It is shorter to count ‘no 6’ and subtract from certainty.
- **WATCH FOR:** 2/6 double-counts (6,6) and ignores the 36-outcome space.

**Idea / recovery hint:** It is shorter to count ‘no 6’ and subtract from certainty.

**Step-by-step board / reveal sequence:**

1. **Slow way —** P(no6 on one die)=5/6.
2. **Slow way —** P(no6 on both)=5/6×5/6=25/36.
3. **Pattern —** P(at least one6)=1−25/36=11/36.
4. **Check —** Direct count: first die6 gives6 outcomes; second die6 with first not6 gives5 more →11 of36.

**Explanation methods:**

1. **See it** — Shade row6 and column6 in a6×6 grid; overlap once →11 cells.
2. **Say it as a story** — Ask whether neither alarm rings; subtract that quiet case from certainty.
3. **Write it mathematically** — 1−(5/6)²=11/36.

**Answer:** 11/36

**Independent check:** Complement and direct disjoint counting agree.

**Common mistake / watch for:** 2/6 double-counts (6,6) and ignores the 36-outcome space.

### PCP_R3_02 (`pc-r3-02`)

**Student-facing prompt:** Six people sit around a circular table. How many distinct seatings are possible if rotations count as the same?

**Prerequisite TOOL cards:** `pc-t4`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Fix one person as the anchor; rotating everyone no longer creates copies.
- **WATCH FOR:** Using6!=720 and counting rotated copies.

**Idea / recovery hint:** Fix one person as the anchor; rotating everyone no longer creates copies.

**Step-by-step board / reveal sequence:**

1. **Try small —** For3 people around a circle, ABC,BCA,CAB are the same rotation.
2. **Slow way —** Fix person A at the top.
3. **Slow way —** Arrange remaining5 people around A:5!=120.
4. **Check —** Linear6!=720 counts each circle6 times (one for each rotation);720/6=120.

**Explanation methods:**

1. **See it** — Pin one chair; rotate the table and see the same neighbours.
2. **Say it as a story** — A necklace has no first bead until you hold one bead fixed.
3. **Write it mathematically** — (6−1)!=5!=120.

**Answer:** 120 circular seatings

**Independent check:** Anchor method and divide-by-rotations method agree.

**Common mistake / watch for:** Using6!=720 and counting rotated copies.

## Exit Check

*Embedded in each topic's Round 3 allocation · notebooks closed*

### EXIT-P (`exit-p`)

**Student-facing prompt:** A fills in 9 h and a leak empties in 18 h. Both are open. Find the filling time and explain the leak sign.

**Prerequisite TOOL cards:** `p-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Capacity18: inlet+2, leak−1.
- **WATCH FOR:** Adding the leak.

**Idea / recovery hint:** Capacity18: inlet+2, leak−1.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Net=2−1=1 part/h; time18 h.
2. **Why —** The leak removes stored water, so its signed rate is negative.

**Explanation methods:**

1. **See it** — 18 cells gain2 and lose1 each hour.
2. **Say it as a story** — Income2, expense1, net saving1.
3. **Write it mathematically** — 1/T=1/9−1/18=1/18.

**Answer:** 18 h

**Independent check:** In18 h inlet supplies2 tanks, leak removes1.

**Common mistake / watch for:** Adding the leak.

### EXIT-TD (`exit-td`)

**Student-facing prompt:** A 150-m train at 72 km/h crosses a pole. Find the time.

**Prerequisite TOOL cards:** `td-t2`, `td-t4`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Pole distance is the train's own length; convert72 km/h.
- **WATCH FOR:** Using72 as m/s.

**Idea / recovery hint:** Pole distance is the train's own length; convert72 km/h.

**Step-by-step board / reveal sequence:**

1. **Slow way —** 72 km/h=20 m/s.
2. **Slow way —** Time=150/20=7.5 s.

**Explanation methods:**

1. **See it** — The tail must move150 m past the pole.
2. **Say it as a story** — A 150-m ribbon clears a pin only after its whole length passes.
3. **Write it mathematically** — t=L/v=150/20=7.5 s.

**Answer:** 7.5 seconds

**Independent check:** 20×7.5=150 m.

**Common mistake / watch for:** Using72 as m/s.

### EXIT-B (`exit-b`)

**Student-facing prompt:** Downstream speed is 18 km/h and upstream speed is 10 km/h. Find boat and stream speeds.

**Prerequisite TOOL cards:** `b-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Average and half-difference.
- **WATCH FOR:** Taking the full difference8 as stream speed.

**Idea / recovery hint:** Average and half-difference.

**Step-by-step board / reveal sequence:**

1. **Slow way —** b=(18+10)/2=14.
2. **Slow way —** s=(18−10)/2=4.

**Explanation methods:**

1. **See it** — +s and−s cancel when added.
2. **Say it as a story** — The walkway adds4 one way and steals4 the other.
3. **Write it mathematically** — b=(D+U)/2=14;s=(D−U)/2=4.

**Answer:** Boat14 km/h; stream4 km/h

**Independent check:** 14±4 gives18 and10.

**Common mistake / watch for:** Taking the full difference8 as stream speed.

### EXIT-PCP (`exit-pcp`)

**Student-facing prompt:** From 7 students, how many ways can a president and secretary be chosen? State why permutation or combination applies.

**Prerequisite TOOL cards:** `pc-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The roles are different.
- **WATCH FOR:** Using7C2 and ignoring roles.

**Idea / recovery hint:** The roles are different.

**Step-by-step board / reveal sequence:**

1. **Slow way —** President7 choices; secretary6.
2. **Pattern —** 7P2=42 because swapping roles changes the result.

**Explanation methods:**

1. **See it** — Two labelled chairs have7 then6 choices.
2. **Say it as a story** — Two badges create different assignments for the same pair.
3. **Write it mathematically** — 7P2=7×6=42.

**Answer:** 42

**Independent check:** 7C2 pairs×2 role orders=21×2=42.

**Common mistake / watch for:** Using7C2 and ignoring roles.

## Practice / Homework

*Not counted in six in-class hours · two per topic*

### Pipes · delayed leak (`hw-p1`)

**Student-facing prompt:** A fills a tank in 10 h. After 2 h a leak that can empty the full tank in 15 h opens. Find total filling time.

**Prerequisite TOOL cards:** `p-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Letting the leak act during the first2 h.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Capacity30: A=3/h. First2 h→6 filled;24 remain.
2. **Slow way —** Then net3−2=1/h;24 h more; total26 h.

**Explanation methods:**

1. **See it** — Shade6 before drawing the leak arrow.
2. **Say it as a story** — A fee starts after two paid hours, not before.
3. **Write it mathematically** — 2/10+(T−2)(1/10−1/15)=1 →T=26.

**Answer:** 26 h

**Independent check:** A runs26 h→78 parts; leak24 h→48 removed; net30.

**Common mistake / watch for:** Letting the leak act during the first2 h.

### Pipes · outlet only later (`hw-p2`)

**Student-facing prompt:** A and B fill in 15 h and 20 h. They work 4 h, then an outlet removes 1/30 tank per hour while A and B remain open. Find total time.

**Prerequisite TOOL cards:** `p-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Applying outlet from time0.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Capacity60:A4,B3. First4 h→28;32 remain.
2. **Slow way —** Later net4+3−2=5/h;32/5=6.4 h; total10.4 h.

**Explanation methods:**

1. **See it** — Tank reaches28/60 before red outlet appears.
2. **Say it as a story** — A new expense begins only after hour4.
3. **Write it mathematically** — 4(1/15+1/20)+(T−4)(1/15+1/20−1/30)=1.

**Answer:** 10 h 24 min

**Independent check:** Contributions: A+B for10.4 h=72.8 parts; outlet6.4 h removes12.8; net60.

**Common mistake / watch for:** Applying outlet from time0.

### Train · bridge (`hw-td1`)

**Student-facing prompt:** A 240-m train at 72 km/h crosses a bridge in 32 s. Find bridge length.

**Prerequisite TOOL cards:** `td-t2`, `td-t4`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Reporting640 as bridge length.

**Step-by-step board / reveal sequence:**

1. **Slow way —** 72 km/h=20 m/s; total crossing distance=20×32=640 m.
2. **Slow way —** Bridge=640−240=400 m.

**Explanation methods:**

1. **See it** — Total front travel includes train and bridge; remove train length.
2. **Say it as a story** — A ribbon plus doorway span gives the full movement.
3. **Write it mathematically** — P=vt−L=640−240=400 m.

**Answer:** 400 m

**Independent check:** Train+bridge=240+400=640=20×32.

**Common mistake / watch for:** Reporting640 as bridge length.

### Meeting (`hw-td2`)

**Student-facing prompt:** Cities are 420 km apart. Cars leave toward each other at 80 and 60 km/h. Find meeting time and distances.

**Prerequisite TOOL cards:** `td-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Subtracting opposite speeds.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Relative speed140; time420/140=3 h.
2. **Slow way —** Distances240 and180 km.

**Explanation methods:**

1. **See it** — Gap loses140 km each hour.
2. **Say it as a story** — Two teams consume a420-task from both ends.
3. **Write it mathematically** — T=420/(80+60)=3.

**Answer:** 3 h; 240 km and 180 km

**Independent check:** 240+180=420.

**Common mistake / watch for:** Subtracting opposite speeds.

### Boat · total trip (`hw-b1`)

**Student-facing prompt:** Boat speed15 km/h; stream3 km/h. Find time for54 km down and36 km up.

**Prerequisite TOOL cards:** `b-t1`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Using15 for both legs.

**Step-by-step board / reveal sequence:**

1. **Slow way —** D=18→54/18=3 h.
2. **Slow way —** U=12→36/12=3 h; total6 h.

**Explanation methods:**

1. **See it** — Different distances happen to create equal3-h time bars.
2. **Say it as a story** — Walkway helps one route and fights the other.
3. **Write it mathematically** — 54/(15+3)+36/(15−3)=6.

**Answer:** 6 h

**Independent check:** 18×3=54 and12×3=36.

**Common mistake / watch for:** Using15 for both legs.

### Boat · recover speeds (`hw-b2`)

**Student-facing prompt:** A boat covers equal distance in 4 h downstream and 6 h upstream. If downstream speed is15 km/h, find distance, upstream, boat and stream speeds.

**Prerequisite TOOL cards:** `b-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Flipping time ratio without grounding one speed.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Distance=15×4=60 km.
2. **Slow way —** U=60/6=10.
3. **Slow way —** b=12.5,s=2.5.

**Explanation methods:**

1. **See it** — Same60-km bar uses4 vs6 time blocks.
2. **Say it as a story** — The slow direction needs two extra hours.
3. **Write it mathematically** — d=DtD=60;U=d/tU=10;b=(D+U)/2.

**Answer:** Distance60 km; U10; boat12.5; stream2.5 km/h

**Independent check:** 12.5±2.5 gives15 and10.

**Common mistake / watch for:** Flipping time ratio without grounding one speed.

### Counting · restricted digits (`hw-pc1`)

**Student-facing prompt:** How many 3-digit numbers can be made from 0,1,2,3,4 without repetition?

**Prerequisite TOOL cards:** `pc-t3`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Using5 choices for first digit.

**Step-by-step board / reveal sequence:**

1. **Decode —** Hundreds digit cannot be0:4 choices.
2. **Slow way —** Tens then4 remaining choices (including0); units3.
3. **Pattern —** 4×4×3=48.

**Explanation methods:**

1. **See it** — Cross out0 above the first slot only.
2. **Say it as a story** — A number's front door does not admit0, later rooms do.
3. **Write it mathematically** — 4·4·3=48; or5P3−4P2=48.

**Answer:** 48

**Independent check:** All5P3=60 sequences minus those starting0 (4P2=12) gives48.

**Common mistake / watch for:** Using5 choices for first digit.

### Probability · complement (`hw-pc2`)

**Student-facing prompt:** A box has 4 faulty and 6 good bulbs. Two are chosen without replacement. Find probability of at least one faulty.

**Prerequisite TOOL cards:** `pr-t2`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Adding4/10+4/10 and double-counting.

**Step-by-step board / reveal sequence:**

1. **Pattern —** Use complement: none faulty means both good.
2. **Slow way —** P(both good)=6/10×5/9=1/3.
3. **Slow way —** At least one faulty=1−1/3=2/3.
4. **Check —** Direct: total10C2=45; both good6C2=15; wanted30→2/3.

**Explanation methods:**

1. **See it** — Shade all45 pairs except the15 all-good pairs.
2. **Say it as a story** — It is easier to count a completely clean pair and subtract.
3. **Write it mathematically** — 1−(6C2/10C2)=1−15/45=2/3.

**Answer:** 2/3

**Independent check:** Complement and combination counting agree.

**Common mistake / watch for:** Adding4/10+4/10 and double-counting.

## Day 1 Carry-over · tools

*Homework support for the skipped Round 3*

### Mixing two simple-interest rates (`d1-si-alligation`)

**Student-facing prompt:** How can two rates produce one average rate?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** The overall rate must lie between the two rates.
2. **Try small —** At8% and12%, a9.6% average is closer to8%, so more money must be at8%.
3. **Slow way —** On ₹10,000, all at8% earns800. Target960 needs160 extra. Moving ₹1 from8% to12% adds4 paise;160/0.04=₹4,000 moves to12%, leaving₹6,000 at8%.
4. **Pattern —** Cross differences: money at8 : money at12 = (12−9.6):(9.6−8)=2.4:1.6=3:2.
5. **Why —** The distances balance the extra interest above the lower rate.
6. **Check —** ₹6,000×8% + ₹4,000×12%=₹960.

**Mini-practice:** ₹20,000 at5% and10% gives7% overall. Split?  
**Mini-practice answer:** Distances3:2 →₹12,000 at5%,₹8,000 at10%.

**Remember:** Average in the middle; each share is proportional to its distance from the other rate.

### Changing SI rates over time (`d1-si-slabs`)

**Student-facing prompt:** How do we handle several simple-interest time slabs?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Every slab still earns on the original principal because this is SI.
2. **Try small —** 5% for2 y then10% for1 y gives total5×2+10×1=20% of P.
3. **Slow way —** Compute rate×years for each slab; add the percentages; match the total to rupees.
4. **Pattern —** Total SI%=Σ(rate×time).
5. **Why —** Each slab is a separate fixed slice of the same original P.
6. **Check —** Calculate each slab's rupee interest separately and add.

**Mini-practice:** 6% for3 y then8% for2 y: total SI%?  
**Mini-practice answer:** 18%+16%=34%.

**Remember:** SI slabs add because every slab uses the original principal.

### Equal time blocks multiply (`d1-ci-blocks`)

**Student-facing prompt:** If money triples in one time block, what happens over repeated equal blocks?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** CI applies the same growth factor to the new pot over every equal block.
2. **Try small —** ₹1→₹3 in7 y; another7 y multiplies₹3 by3 →₹9.
3. **Slow way —** Tripling blocks:3,9,27,81 =3¹,3²,3³,3⁴.
4. **Pattern —** k times in t years → k^n times in n·t years.
5. **Why —** CI multiplies the whole current pot; it does not add equal rupee slices.
6. **Check —** Run the block factor one block at a time.

**Mini-practice:** Doubles in5 years. When8 times?  
**Mini-practice answer:** 8=2³ →3 blocks→15 years.

**Remember:** Equal CI time blocks multiply factors.

### Consecutive-year interest and the Tree (`d1-ci-consecutive`)

**Student-facing prompt:** Why does next year's interest exceed this year's by R% of this year's interest?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** This year's interest joins the pot before next year.
2. **Try small —** At10%, interest100 this year adds10 extra interest next year.
3. **Slow way —** Next interest = base interest + R% of all earlier interest boxes.
4. **Pattern —** For consecutive years, extra = next−current = R% of current-year interest when the rate is constant.
5. **Why —** The old interest is now principal for the next period.
6. **Check —** Use a year-by-year pot table.

**Mini-practice:** Interest200 then220. Rate?  
**Mini-practice answer:** Extra20 is10% of200 →10%.

**Remember:** The child box is R% of its parent interest box.

### Negative work and repeating cycles (`d1-tw-negative`)

**Student-facing prompt:** What if someone destroys work or workers take turns?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Builder work is positive; breaker work is negative.
2. **Try small —** Builder+4/day and breaker−1/day → net+3/day.
3. **Slow way —** For a repeating schedule, total one complete cycle first, use full cycles, then finish the leftover in the correct next turn.
4. **Pattern —** Signed rates handle creation/destruction; cycle totals handle turn-taking.
5. **Why —** The same total-work scale records additions and removals consistently.
6. **Check —** Sum each person's signed contribution over their actual working time.

**Mini-practice:** Total22; A does3 on day1, B does2 on day2, repeat. Time?  
**Mini-practice answer:** 4 cycles=20 in8 days;2 left; A needs2/3 day →8⅔ days.

**Remember:** Breakers are negative. Cycles: full cycles first, then the leftover. This is exactly the inlet/leak model in Pipes.

### Man-hours and comparing teams (`d1-tw-manhours`)

**Student-facing prompt:** How do team size, hours and days combine?

**Teacher cues:**
- **TEACH:** Predict every next line before revealing it; then do the Try-it prompt live.

**Step-by-step board / reveal sequence:**

1. **Decode —** Work = people × hours/day × days × one-person efficiency.
2. **Try small —** 4 equal workers for5 days =20 worker-days.
3. **Slow way —** When two teams finish the same job, set their total work expressions equal.
4. **Pattern —** Use that equality to recover relative efficiency, then price the new team.
5. **Why —** Same completed job means same total work despite different team composition.
6. **Check —** Both original teams must evaluate to the same work units.

**Mini-practice:** 6 people×8 h×10 d?  
**Mini-practice answer:** 480 person-hours at one common efficiency.

**Remember:** Same job → equal total people-hours after applying worker efficiency.

## Day 1 Carry-over · skipped Round 3

*Homework · exact Day 1 questions with full explanations*

### SI_R3_01 (`si-r3-01`)

**Student-facing prompt:** ₹10,000 is lent in two parts: one at 8% p.a. and the other at 12% p.a. simple interest. If the total annual interest is ₹960, find each part.

**Prerequisite TOOL cards:** `d1-si-alligation`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** First find the overall rate:960/10,000=9.6%.
- **WATCH FOR:** Swapping the ratio even though9.6 is closer to8.

**Idea / recovery hint:** First find the overall rate:960/10,000=9.6%.

**Step-by-step board / reveal sequence:**

1. **Decode —** Overall rate=960/10,000×100=9.6%.
2. **Slow way —** At8% for all money, interest would be800; target is160 more.
3. **Slow way —** Moving₹1 from8% to12% adds4%=₹0.04;₹160/0.04=₹4,000 at12%.
4. **Slow way —** Remaining₹6,000 is at8%.
5. **Pattern —** Alligation check:(12−9.6):(9.6−8)=3:2.
6. **Check —** 480+480=960.

**Explanation methods:**

1. **See it** — Use a seesaw with9.6 between8 and12; the closer side gets more money.
2. **Say it as a story** — Moving money from the low-rent room to the high-rent room earns4 extra paise per rupee.
3. **Write it mathematically** — x·0.08+(10000−x)·0.12=960 →x=6000.

**Answer:** ₹6,000 at 8% and ₹4,000 at 12%

**Independent check:** Direct interest totals ₹960; the weighted average is9.6%.

**Common mistake / watch for:** Swapping the ratio even though9.6 is closer to8.

### SI_R3_02 (`si-r3-02`)

**Student-facing prompt:** A person borrows a sum at 5% p.a. for the first 3 years, 9% p.a. for the next 5 years, and 15% p.a. beyond 8 years. If the total simple interest at the end of 12 years is ₹12,000, find the sum borrowed.

**Prerequisite TOOL cards:** `d1-si-slabs`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Beyond8 years up to12 means4 years at15%.
- **WATCH FOR:** Using15% for all12 years or treating ‘beyond8’ as8 years.

**Idea / recovery hint:** Beyond8 years up to12 means4 years at15%.

**Step-by-step board / reveal sequence:**

1. **Decode —** Slabs:3 y at5%,5 y at9%,4 y at15%.
2. **Slow way —** Total%=5×3+9×5+15×4=15+45+60=120%.
3. **Slow way —** 120% of P=₹12,000 →1%=₹100 →P=₹10,000.
4. **Check —** ₹1,500+₹4,500+₹6,000=₹12,000.

**Explanation methods:**

1. **See it** — Draw a12-year bar split3|5|4 and label each rate.
2. **Say it as a story** — The same house has three rent periods; each rent is still charged on the same house price.
3. **Write it mathematically** — I=P(5·3+9·5+15·4)/100=1.2P.

**Answer:** ₹10,000

**Independent check:** Separate rupee interest for all three slabs sums to₹12,000.

**Common mistake / watch for:** Using15% for all12 years or treating ‘beyond8’ as8 years.

### CI_R3_01 (`ci-r3-01`)

**Student-facing prompt:** (a) A sum triples (3×) in 7 years at compound interest; in how many years will it become 81 times (81×)? (b) ₹4,800 becomes ₹6,000 in 4 years at compound interest; what will it amount to in 12 years?

**Prerequisite TOOL cards:** `d1-ci-blocks`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Equal time blocks repeat the same multiplier on the new pot.
- **WATCH FOR:** Scaling time linearly by81/3; CI multiplies rather than adds.

**Idea / recovery hint:** Equal time blocks repeat the same multiplier on the new pot.

**Step-by-step board / reveal sequence:**

1. **Slow way —** (a)81=3×3×3×3, so four7-year tripling blocks →28 years.
2. **Decode —** (b) One4-year factor=6000/4800=5/4.
3. **Slow way —** 12 years=3 blocks:4800→6000→7500→9375.
4. **Check —** 4800×(5/4)^3=4800×125/64=9375.

**Explanation methods:**

1. **See it** — Four equal7-year boxes carry factors3,3,3,3.
2. **Say it as a story** — A photocopier triples the whole stack each round; the next round starts from the larger stack.
3. **Write it mathematically** — 3^4=81→4·7=28; 4800(5/4)^3=9375.

**Answer:** (a) 28 years; (b) ₹9,375

**Independent check:** Step through each equal block; both paths reproduce the supplied intermediate amount.

**Common mistake / watch for:** Scaling time linearly by81/3; CI multiplies rather than adds.

### CI_R3_02 (`ci-r3-02`)

**Student-facing prompt:** (a) The compound interests for two consecutive years are ₹225 and ₹238.50. Find the rate of interest. (b) For a sum over 2 years, SI = ₹2,700 and CI = ₹2,781. Find the rate of interest.

**Prerequisite TOOL cards:** `d1-ci-consecutive`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** The extra in the next year is interest earned on an earlier interest box.
- **WATCH FOR:** Dividing81 by the full two-year SI2700 instead of the one-year base box1350.

**Idea / recovery hint:** The extra in the next year is interest earned on an earlier interest box.

**Step-by-step board / reveal sequence:**

1. **Decode —** (a) Extra=238.50−225=13.50.
2. **Slow way —** 13.50 is R% of225 →R=13.50/225×100=6%.
3. **Decode —** (b) One-year SI box=2700/2=1350.
4. **Slow way —** CI−SI=2781−2700=81, the year-2 child box.
5. **Slow way —** 81 is R% of1350 →R=6%.
6. **Check —** P=1350/0.06=22500; CI at6% for2 y=22500(1.06²−1)=2781.

**Explanation methods:**

1. **See it** — Draw a1350 top box and an81 child below it.
2. **Say it as a story** — Last year's rent joins the house and creates a small extra rent next year.
3. **Write it mathematically** — R=(I₂−I₁)/I₁×100; for (b), R=(CI−SI)/(SI/2)×100.

**Answer:** (a) 6%; (b) 6%

**Independent check:** A full principal-and-amount calculation confirms both rates.

**Common mistake / watch for:** Dividing81 by the full two-year SI2700 instead of the one-year base box1350.

### TW_R3_01 (`tw-r3-01`)

**Student-facing prompt:** (a) X, Y, and Z take 36, 54, and 108 days respectively. X works alone on Day 1 and Day 2, and all three work on Day 3, repeating this 3-day cycle. Find the total days to finish. (b) A builds a wall in 8 days; B breaks it in 3 days. A works alone for 4 days, then B joins A for 2 days. How many days will A alone take to finish the remaining wall?

**Prerequisite TOOL cards:** `d1-tw-negative`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Use one full cycle for (a); give the breaker a negative rate for (b).
- **WATCH FOR:** Treating B as positive or inventing a partial cycle when nine complete cycles finish exactly.
- **SAY / CUSTOM CUE:** SAY: “Part (b) is today's Pipes bridge: builder A is an inlet; breaker B is a leak. Positive and negative rates are the same model.”

**Idea / recovery hint:** Use one full cycle for (a); give the breaker a negative rate for (b).

**Step-by-step board / reveal sequence:**

1. **Slow way —** (a) Work108: X=3,Y=2,Z=1 per day.
2. **Slow way —** Cycle=3+3+(3+2+1)=12 in3 days.
3. **Slow way —** 108/12=9 cycles→27 days, no leftover.
4. **Slow way —** (b) Work24: A=+3/day,B=−8/day.
5. **Slow way —** A alone4 days:+12. Together2 days:(3−8)×2=−10. Net built=2.
6. **Slow way —** Remaining22; A needs22/3=7⅓ days.
7. **Check —** 2+3×7⅓=24.

**Explanation methods:**

1. **See it** — Use a3-day cycle strip; for (b), draw A arrows in and B arrows out.
2. **Say it as a story** — A adds bricks while B steals bricks—the same story as a tap and a leak.
3. **Write it mathematically** — Cycle work=12;108/12·3=27. Wall balance=4·3+2(3−8)=2; remainder22/3 days.

**Answer:** (a) 27 days; (b) 7⅓ days

**Independent check:** Cycle total exactly divides108; signed wall contributions total24.

**Common mistake / watch for:** Treating B as positive or inventing a partial cycle when nine complete cycles finish exactly.

### TW_R3_02 (`tw-r3-02`)

**Student-facing prompt:** 6 men working 8 hrs/day finish a job in 15 days; 10 women working 9 hrs/day finish it in 12 days. In how many days will 8 men and 6 women working 10 hrs/day finish twice the work?

**Prerequisite TOOL cards:** `d1-tw-manhours`

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** Equal completed jobs let us compare one man-hour with one woman-hour.
- **WATCH FOR:** Forgetting ‘twice the work’ or assuming men and women have equal individual efficiency.

**Idea / recovery hint:** Equal completed jobs let us compare one man-hour with one woman-hour.

**Step-by-step board / reveal sequence:**

1. **Slow way —** Men job=6×8×15=720 man-hours; women job=10×9×12=1080 woman-hours.
2. **Pattern —** 720M=1080W → one man-hour=1.5 woman-hours → efficiency M:W=3:2.
3. **Slow way —** One job=720×3=2160 units; twice=4320.
4. **Slow way —** New team per hour=8×3+6×2=36; per10-hour day=360.
5. **Slow way —** Days=4320/360=12.
6. **Check —** Women route:1080×2=2160 units for one job.

**Explanation methods:**

1. **See it** — Stack person-hour blocks and relabel both old teams as the same2160-unit job.
2. **Say it as a story** — Two different teams deliver the same project, revealing the exchange rate between their work-hours.
3. **Write it mathematically** — 6·8·15·M=10·9·12·W; M:W=3:2; days=2·2160/[10(8·3+6·2)]=12.

**Answer:** 12 days

**Independent check:** Both original teams evaluate to2160 units; new team produces360 per day.

**Common mistake / watch for:** Forgetting ‘twice the work’ or assuming men and women have equal individual efficiency.

### Attempt H · CI_R3_01(a) (`bug-h`)

**Student-facing prompt:** Since the sum becomes 3 times in 7 years, to become 81 times it will take 7 × 81/3 = 189 years.

**Teacher cues:**
- **ASK:** Correct or flawed? Find the FIRST wrong line.
- **WAIT:** 20–30 seconds.
- **HINT IF STUCK:** CI repeats a multiplier over equal blocks; it is not a straight-line scale.
- **WATCH FOR:** Using linear proportion on multiplicative growth.

**Idea / recovery hint:** CI repeats a multiplier over equal blocks; it is not a straight-line scale.

**Step-by-step board / reveal sequence:**

1. **Fix —** First wrong step:81/3 treats compound growth as additive.
2. **Fix —** 3→9→27→81 is four tripling blocks.
3. **Fix —** 4×7=28 years.

**Explanation methods:**

1. **See it** — Draw four boxes labelled×3 rather than one straight ruler.
2. **Say it as a story** — A snowball triples the entire new ball each round.
3. **Write it mathematically** — 81=3^4, not3×27 years; time=4·7=28.

**Answer:** Flawed; 28 years

**Independent check:** 3^4=81, so four equal7-year blocks are necessary and sufficient.

**Common mistake / watch for:** Using linear proportion on multiplicative growth.

## Reflection

*Write before checking notes*

### REF-01 (`ref-01`)

**Student-facing prompt:** Write the four Day 2 KEY rules in your own words, then underline the common idea shared by Pipes, Time & Distance and Boats.

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Writing four disconnected formulas without the meaning or conditions.

**Step-by-step board / reveal sequence:**

1. Pipes: signed rates. TD: distance=speed×time with units. Boats: relative speed on water. P/C/P: verified counting before probability.

**Explanation methods:**

1. **See it** — Draw four rooms linked by one rate engine and one counting tree.
2. **Say it as a story** — Three rooms move a quantity through time; the fourth counts possible worlds.
3. **Write it mathematically** — Pipes/TD/Boats are linear rate models; probability is favourable/total outcomes.

**Answer:** The shared idea is rate × time = total; P/C/P builds and filters a sample space.

**Independent check:** Each rule should reconstruct a method, not merely name a topic.

**Common mistake / watch for:** Writing four disconnected formulas without the meaning or conditions.

### REF-02 (`ref-02`)

**Student-facing prompt:** Name one silent error from today and the independent check that would catch it.

**Teacher cues:**
- **ASK:** What is the first thing we know, and what is being asked?
- **WAIT:** 20–30 seconds.
- **WATCH FOR:** Naming an error but giving no check that would expose it.

**Step-by-step board / reveal sequence:**

1. Examples: leak added; mixed units; arithmetic average for equal distances; permutation used for a committee; 11 dice sums treated equally.

**Explanation methods:**

1. **See it** — Point to the first wrong arrow, unit or sample-space cell.
2. **Say it as a story** — Describe what the wrong answer would make impossible in real life.
3. **Write it mathematically** — Substitute, recompute by a second method, or verify total probability=1.

**Answer:** Any valid error + a specific check.

**Independent check:** The named check must actually fail on the chosen wrong working.

**Common mistake / watch for:** Naming an error but giving no check that would expose it.

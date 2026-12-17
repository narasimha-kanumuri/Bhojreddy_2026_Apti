# Day 4 Pre-Class Primer
## Clocks · Calendar · Data Interpretation

**Use:** Discuss this for **12–15 minutes before opening the question cards**. It is a compact front-of-class guide for students and a speaking guide for the teacher.

> **What is already in `day4 5.html`?** The site already has a **Before Class** readiness card, topic-by-topic ELI5 explanations, “Remember” rules, analogies, worked examples, common mistakes, and teacher help. What it does **not** provide in one place is this consolidated vocabulary + memory-key + shortcut briefing. Use this file first; then use the site for practice.

---

## 1. First language to establish

| Term | Student-friendly definition | Fast check |
|---|---|---|
| **Base** | The value we compare against or start from. | In percentage growth, the **old** value is usually the base. |
| **Unit** | What a number measures: degrees, minutes, days, offers, rupees, percent, etc. | Write the unit beside every answer. |
| **Cycle** | A pattern that returns to its start. | Clock: 360°. Week: 7 days. |
| **Modulo / remainder** | What remains after removing complete cycles. | `100 mod 7 = 2`. |
| **Relative speed** | How quickly the gap between two moving objects changes. | Same direction → subtract speeds; opposite directions → add. |
| **Denominator** | The “compared with what?” number in a fraction. | Circle it before calculating a percentage. |

### One sentence for the class

> “Today is mostly three questions: **What is the cycle? What is the base? What are the units?**”

---

# 2. Clocks

## Essential definitions

| Term | Meaning |
|---|---|
| **Hour mark** | One of 12 equal divisions of the clock: `360° ÷ 12 = 30°`. |
| **Minute-hand speed** | `360° ÷ 60 = 6° per minute`. |
| **Hour-hand speed** | `360° ÷ 720 = 0.5° per minute`. The hour hand never stays fixed between hours. |
| **Relative speed of the hands** | `6 − 0.5 = 5.5° per minute`. |
| **Smaller angle** | The angle between the hands that is at most `180°`. |
| **Coincide / opposite / right angle** | Separation is `0° / 180° / 90°`. |
| **Gain or loss** | A faulty clock shows more or less elapsed time than reality. |

## Memory keys

- **`30 – 6 – 0.5 – 5.5`**  
  Hour mark = 30°; minute hand = 6°/min; hour hand = 0.5°/min; relative speed = 5.5°/min.
- **“Positions first; subtract second.”**  
  At `H:M`: hour position = `30H + 0.5M`; minute position = `6M`.
- **“More than 180? Take the other way.”**  
  If the raw gap is above 180°, smaller angle = `360° − raw gap`.
- **“Shown over real is a rate.”**  
  A fast/slow clock problem is a ratio problem, not an addition problem.

## Analogies that make the formulas stick

1. **Two runners on a circular track**  
   The minute hand runs at 6°/min and the hour hand at 0.5°/min. The faster runner gains 5.5° each minute.
2. **The hour hand creeps**  
   At 3:30 it has walked halfway from 3 to 4. It is not still pointing at 3.
3. **Faulty clock as a wrong step counter**  
   If it counts 65 minutes while 60 real minutes pass, scale its count back by `60/65`.
4. **Mirror as folding the clock on the 12–6 line**  
   Left and right swap; top and bottom remain.

## Experienced-pro shortcuts — with safe-use rules

### A. Angle at a known time

`Raw gap = |30H − 5.5M|`

If raw gap `> 180°`, answer `360° − raw gap`.

**Why it works:**  
`|(30H + 0.5M) − 6M| = |30H − 5.5M|`.

**Example:** At 8:20, `|240 − 110| = 130°`.

### B. Time when a given smaller angle occurs

Use the complete equation:

`30H − 5.5M = ±θ + 360k`, where `k` is an integer.

Keep only solutions with `0 ≤ M < 60` for the requested hour.

**Why not use only `(30H ± θ)/5.5`?** It can miss a valid answer when a hand has crossed 12; `360k` handles wraparound.

### C. Standard counts

| Event | In 12 hours | In 24 hours |
|---|---:|---:|
| Hands together | 11 | 22 |
| Hands opposite | 11 | 22 |
| Right angles | 22 | 44 |

**Reason:** Consecutive meetings are `360 ÷ 5.5 = 720/11` minutes apart. Between two meetings, the separation reaches 90° and 270°, giving two right angles.

### D. Fast and slow clocks

For **elapsed time**:

- Gains `G` minutes per real hour: `real = shown × 60/(60 + G)`.
- Loses `L` minutes per real hour: `real = shown × 60/(60 − L)`.

**Sanity check:** If a clock is fast, real elapsed time must be **less** than shown elapsed time.

### E. Mirror clock

`Mirror time = (12:00 − shown time) mod 12 hours`.

The common `11:60 − time` method is equivalent only when 12 is handled as 0 and the result is normalised.

## Biggest clock traps

- Freezing the hour hand exactly on the hour number.
- Using 6°/min as the relative speed instead of 5.5°/min.
- Forgetting to choose the smaller angle.
- Keeping a negative minute or `M ≥ 60` in a specified-hour question.
- Adding/subtracting faulty-clock error without first establishing the shown:real ratio.

---

# 3. Calendar

## Essential definitions

| Term | Meaning |
|---|---|
| **Odd days** | Days left after removing complete weeks: `days mod 7`. It does **not** mean odd-numbered dates. |
| **Normal year** | 365 days = 52 weeks + 1 odd day. |
| **Leap year** | 366 days = 52 weeks + 2 odd days. |
| **Century year** | A year ending in `00`; it is leap only if divisible by 400. |
| **Same calendar** | Same weekday on 1 January **and** same year type (normal/leap). |

## Memory keys

- **“Weeks disappear; leftovers move.”** Only the remainder after division by 7 changes the weekday.
- **Normal `+1`; leap `+2`.**
- **Leap rule: `4`, except `100`, rescued by `400`.**  
  2024 ✓, 1900 ✗, 2000 ✓, 2100 ✗.
- **Month conversion, not month memorisation:**  
  31 days → 3 odd days; 30 → 2; 28 → 0; 29 → 1.
- **Always ask: “Did the interval cross 29 February?”**

## Analogy

**Seven-seat merry-go-round:** every seven moves returns to the same seat. A 365-day spin is 52 full rounds plus one seat, so the weekday moves by one.

## Experienced-pro shortcuts — with safe-use rules

### A. Century-cycle values

Measured **cumulatively from the start of a Gregorian 400-year cycle**:

| Years completed | Odd days |
|---:|---:|
| 100 | 5 |
| 200 | 3 |
| 300 | 1 |
| 400 | 0 |

**Warning:** These are cycle-boundary values, not a guarantee for every arbitrary rolling 100- or 300-year interval.

### B. Same-calendar test

Two years share a calendar only when:

1. Their 1 January weekdays match, and
2. Both are normal years or both are leap years.

A 28-year repetition can work when no exceptional century year interferes, but it is a **candidate**, not proof. Verify the leap pattern and total shift modulo 7.

### C. Date-shift method

1. Convert complete years to odd days.
2. Convert complete months to odd days.
3. Add the date offset required by the chosen convention.
4. Reduce modulo 7.
5. State the weekday mapping used.

**Professional habit:** Fix one convention before calculating. Do not mix “days completed before the date” with “including the date.”

## Biggest calendar traps

- Thinking “odd days” means 1st, 3rd, 5th, etc.
- Treating every year divisible by 4 as leap and forgetting 1900/2100.
- Adding full day counts instead of reducing modulo 7 as you go.
- Crossing February without checking whether that February has 28 or 29 days.
- Using a repeat-calendar shortcut without checking the leap type.

---

# 4. Data Interpretation (DI)

## Essential definitions

| Term | Formula / meaning |
|---|---|
| **Share of total** | `part ÷ total × 100`. |
| **Percentage change** | `(new − old) ÷ old × 100`. |
| **Percentage points** | Direct subtraction of two percentages. Example: 40% → 45% = +5 points. |
| **Ratio** | Comparison in the requested order, simplified by a common factor. |
| **Average** | `total ÷ number of values`. |
| **Weighted average** | `Σ(count × value) ÷ Σ(count)`. Bigger groups count more. |
| **CAGR** | Constant compounded yearly rate: `(final/initial)^(1/n) − 1`. Use only when an equivalent compounded annual rate is requested. |

## Memory keys

- **“Title → units → labels → axis start → calculate.”**
- **“Share uses whole; growth uses old; points subtract.”**
- **“Ratio order follows word order.”** If asked A:B, do not answer B:A.
- **“More people pull harder.”** That is why combined averages need weights.
- **“Biggest increase is not necessarily biggest percentage increase.”** Compare change with each item’s own old value.

## Analogies

1. **Chart as a witness statement** — check who, what, units, and scale before trusting it.
2. **Share as a pizza slice** — part compared with the whole pizza.
3. **Weighted average as a seesaw** — the larger group pulls the average toward itself.
4. **Percentage change as a rubber band** — the same absolute stretch is a larger percentage of a shorter original band.

## Experienced-pro shortcuts — with explanations

### A. Convert growth to a multiplier

`new ÷ old = multiplier`; then `percentage growth = (multiplier − 1) × 100`.

Example: `180/120 = 1.5`, so growth = `0.5 = 50%`.

### B. Compare fractions before converting to decimals

To compare `a/b` and `c/d`, compare `ad` and `bc` when denominators are positive. This is often faster and avoids rounding.

### C. Average of equally spaced values

If values form an arithmetic sequence, the average is the middle value; equivalently `(first + last)/2`.

Example: average of 90, 99, 108 is 99.

### D. Weighted-average range check

A weighted average with positive weights must lie between the smallest and largest component averages. If it does not, the setup is wrong.

### E. Reverse check for percentage change

After calculating rate `r`, verify:

- Increase: `old × (1 + r) = new`.
- Decrease: `old × (1 − r) = new`.

### F. Do not average successive growth rates to get CAGR

Successive percentages usually act on different bases. For 60 → 54 → 72, the arithmetic mean of −10% and +33.3% is not the equivalent annual compounded rate. Over two years:

`CAGR = √(72/60) − 1 ≈ 9.54%`.

## Biggest DI traps

- Calculating before reading title, units, labels, legend, or axis origin.
- Dividing percentage change by the **new** value instead of the old value.
- Confusing +5 percentage points with +5%.
- Averaging group averages without using group sizes.
- Picking the largest numerical increase when the question asks for largest percentage increase.
- Reporting a ratio in reverse order.

---

# 5. Teacher’s 12–15 minute opening plan

| Time | What to do | Exact prompt |
|---:|---|---|
| 0–2 min | Establish the three questions | “What is the cycle? What is the base? What are the units?” |
| 2–5 min | Draw one clock | “Why is the hour hand not fixed at 3 at 3:30?” Derive 6, 0.5, and 5.5. |
| 5–8 min | Walk around a 7-day cycle | “What remains after 365 ÷ 7?” Then test 1900 vs 2000. |
| 8–11 min | Put 120 → 180 on the board | Ask for numerical change, percentage change, and the correct base. |
| 11–13 min | Diagnose quickly | Ask the three readiness questions below. |
| 13–15 min | Set class behaviour | “Attempt first, name the base and unit, then reveal the explanation.” |

## Three readiness questions

1. **Clock:** How far does the hour hand move in 20 minutes?  
   **Answer:** `20 × 0.5 = 10°`.
2. **Calendar:** If a normal year begins on Monday, what weekday does the next normal year begin on?  
   **Answer:** Tuesday (`+1`).
3. **DI:** A value rises from 80 to 100. What is the percentage increase?  
   **Answer:** `(20/80) × 100 = 25%`.

### Decision rule

- **3 correct:** Start the main cards.
- **2 correct:** Start, but keep the formulas visible on the board.
- **0–1 correct:** Spend five extra minutes on the clock-runner, seven-seat cycle, and old-value-as-base analogies; then use only Tool and Easy cards first.

---

# 6. Board-ready final summary

```text
THREE QUESTIONS: CYCLE? BASE? UNITS?

CLOCKS
30° per hour mark | minute 6°/min | hour 0.5°/min | gap 5.5°/min
Angle = |30H − 5.5M|; if >180°, use 360° − angle
Given angle: 30H − 5.5M = ±θ + 360k; keep 0 ≤ M < 60

CALENDAR
Odd days = days mod 7
Normal year +1 | leap year +2
Leap: ÷4, except centuries must be ÷400

DI
Share = part/whole
% change = (new−old)/old
Percentage points = subtract the percentages
Weighted average = Σ(weight×value)/Σweight
```

## Final teacher reminder

Do not reward only speed. Ask fast students to justify a shortcut, test a boundary case, or explain a tempting wrong option. Give beginners the picture first, then one numerical example, and only then the formula.

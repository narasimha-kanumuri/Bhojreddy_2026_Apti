# Day 3 Pre-Class Consolidated Notes

> Student-shareable primer. It contains definitions, examples, memory keys and bug fixes, but no assessed answer key.

## Exact six-hour topic allocation

| Concept | Time | Weighted assessed questions | Per round |
|---|---:|---:|---:|
| Syllogisms | 120 min | 20 | 4 |
| Seating Arrangements | 120 min | 20 | 4 |
| Mirror Images | 60 min | 10 | 2 |
| Data Sufficiency | 60 min | 10 | 2 |
| **Total** | **360 min** | **60** | **12** |

Each of the five rounds—Easy, Medium, Hard, Tough and Difficult—uses 20 minutes for Syllogisms, 20 for Seating Arrangements, 10 for Mirror Images and 10 for Data Sufficiency. The shared opening/tools/exit block uses the same 2:2:1:1 weighting, preserving 120:120:60:60 exactly.

## Start

### Day 3 map and exact time contract

Four concepts only: Syllogisms, Seating Arrangements, Mirror Images, Data Sufficiency. The exact six-hour allocation is 120, 120, 60 and 60 minutes respectively.

### Five-round rhythm

Every round follows the same sequence: all four concepts appear before the extra practice for the two 2-hour concepts. Each 60-minute round uses 20 min Syllogisms, 20 min Seating, 10 min Mirror Images and 10 min Data Sufficiency.

## Before class

### Readiness checks

1) What does “only A are B” mean? 2) For a person facing south, which way is personal right on the page? 3) Reflect (2,3) in x=5. 4) Why must data-sufficiency statements be tested separately?

### 12-minute opening plan

0–2 min: state the four concepts and 120:120:60:60 contract. 2–5: readiness checks. 5–8: model-first tools. 8–10: one bug per concept. 10–12: begin the Easy cross-concept cycle.

## Syllogisms

### Definitions and memory key

ALL: subset. NO: disjoint. SOME: at least one witness. ONLY A are B means B→A. Memory key: universals restrict; existentials create.

### Worked example

All cats are animals. No animals are machines. Some pets are cats. Therefore some pets are not machines: the pet-cat witness moves into animals and hits the machine barrier.

### Bug lab

Bug: “All A are B” becomes “All B are A.” Fix: draw A inside B and trace the arrow A→B only. Bug: a universal statement is used to invent a member. Fix: only “some” creates a witness.

## Seating

### Definitions and memory key

Physical direction belongs to the page; personal direction belongs to the person. Facing north: personal right is page-right. Facing south: personal right is page-left. Centre-facing circle: right is anticlockwise; outside-facing: right is clockwise.

### Worked example

Seats 1–4 hold A, B, C, D. B faces south. Two seats to B’s personal right means move toward lower seat numbers: 2→1, then there is no second legal seat. Boundary checks matter in rows.

### Bug lab

Bug: use page-right for everyone. Fix: stand in the person’s shoes. Bug: count the starting person as 1. Fix: the first move reaches count 1. Bug: redraw instead of auditing. Fix: read every clue backward.

## Mirror

### Definitions and formulas

Across x=a: (x,y)→(2a−x,y). Across y=b: (x,y)→(x,2b−y). Across y=x: swap coordinates. Across y=−x: (x,y)→(−y,−x).

### Worked example

Reflect P(2,3) in x=5: x′=10−2=8 and y stays 3, so P′=(8,3). Inverse check: reflect (8,3) in x=5 to recover (2,3).

### Bug lab

Bug: negate x for every vertical mirror. Fix: that works only for x=0. Bug: treat reflection as rotation. Fix: measure perpendicular distance. Bug: change operation order. Fix: write every intermediate point.

## Data Sufficiency

### Definitions and code order

Target first. Then I alone, reset, II alone, then together. Codes: I alone; II alone; either alone; together only; even together insufficient.

### Worked example

What is real x? I. x²=49 gives ±7, not unique. II. x>0 gives many values. Together x=7, so both together are sufficient and neither alone is.

### Bug lab

Bug: combine early. Fix: reset between I and II. Bug: compute a value and stop. Fix: ask whether another legal model exists. Bug: treat inconsistency as uniqueness. Fix: zero legal models is not one unique answer.

## Close

### Professional shortcuts—and limits

Syllogisms: hunt witnesses and barriers. Seating: anchor → number → place → face → query → reverse-audit. Mirror: write the formula beside each stage. Data Sufficiency: search for two models before doing long algebra.

### Board-ready memory strip

Syllogisms: universals restrict; existentials create; only reverses the arrow. Seating: anchor → number → place → face → query → reverse-audit. Mirror: preserve perpendicular distance; write every intermediate point. Data Sufficiency: target → I → reset → II → together → code.

### Exit check

Explain one bug you will now catch, one representation you will draw first, and one independent check you will use.

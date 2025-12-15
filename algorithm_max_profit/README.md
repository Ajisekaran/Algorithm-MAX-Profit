# Max Profit Problem

This project solves the **Max Profit optimization problem** 

## Problem Summary
Mr. X owns infinite land but can develop **only one property at a time**.
Each completed property earns money for the **remaining operational time**.

### Property Details
| Property | Build Time | Earnings per Unit Time |
|--------|------------|------------------------|
| Theatre (T) | 5 | $1500 |
| Pub (P) | 4 | $1000 |
| Commercial Park (C) | 10 | $2000 |

## Objective
Given `n` time units, determine the **optimal mix of properties** that maximizes total earnings.

---

## Approach
- Use **depth-first search (backtracking)** to explore all valid build sequences
- Ensure:
  - No parallel construction
  - Only completed properties generate revenue
- For each completed property, calculate:
    remaining_time × earning_per_unit
- Track the combination that produces the maximum earnings

This approach is chosen for **clarity and correctness**, given the small and fixed number of property types.

---

## How to Run

### Prerequisites
- Node.js installed

### Run command
```bash
node maxProfit.js

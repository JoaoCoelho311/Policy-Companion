# Search Test Cases

---

# TC-001

## Title

Search by Policy Name

## Input

`adult`

## Expected Result

- Adult KB
- Adult QA Contact
- Adult Urgent Guidance
- Adult Calibrations
- Adult Updates

## Status

✅ Passed

---

# TC-002

## Title

Search by Content Misinformation

## Input

`content`

## Expected Result

- Content Misinformation KB
- Content Misinformation QA Contact
- Content Misinformation Urgent Guidance
- Content Misinformation Calibrations
- Content Misinformation Updates

## Status

✅ Passed

---

# TC-003

## Title

Search Relevance Ranking

## Input

`con`

## Current Result

Search results are returned using the `includes()` matching method.

## Expected Result

Results should be ordered by relevance:

1. Exact Match
2. Starts With
3. Contains

## Example

**Input**

`con`

**Expected Priority**

- Content Misinformation KB
- Content Misinformation QA Contact
- Content Misinformation Calibrations
- Circumvention KB
- Circumvention QA Contact

## Status

🚧 Open

## Priority

Low

## Target Version

v1.1

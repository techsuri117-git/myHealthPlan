# T03 — ClaimsList Component

## Purpose
Display the member's submitted claims in a simple table.
Fetches claims from GET /claims on mount.

## Depends On
T01 (claimsService)

## Feature Scenarios Enabled
- Scenario 3: Member views their submitted claims

## File to Create

### `frontend/src/components/ClaimsList.jsx`

```jsx
import { useState, useEffect } from 'react'
import { fetchClaims } from '../services/claimsService'

export default function ClaimsList({ refreshTrigger }) {
  /**
   * Props:
   *   refreshTrigger — a number that increments each time a new claim
   *                    is submitted. useEffect re-runs when it changes,
   *                    causing the list to reload.
   *
   * State:
   *   claims  — array of claim objects
   *   loading — boolean
   *   error   — string
   *
   * On mount (and when refreshTrigger changes):
   *   Call fetchClaims() and store results in claims state.
   */
}
```

UI requirements:
- `<h2>` with text "My Claims"
- While loading: show `<p>Loading claims...</p>`
- On error: show `<p className="error">{error}</p>`
- If no claims: show `<p>No claims submitted yet.</p>`
- If claims exist: render a `<table>` with columns:
  - Claim ID | Type | Date of Service | Provider | Amount | Status
- Each row shows one claim's data
- `billed_amount` formatted as `$250.00` (use `toFixed(2)`)

Rules:
- useEffect dependency array must include `refreshTrigger`.
- Do not add delete or edit buttons — view only.
- No inline styles — use className only.

## Acceptance Criteria
- [ ] Table renders with correct column headers.
- [ ] Claims load automatically when component mounts.
- [ ] List refreshes when `refreshTrigger` changes.
- [ ] "No claims submitted yet." shows when list is empty.

## Agent Prompt
> Read `specs/08_react_claims/skill.md` for project conventions.
> Create `frontend/src/components/ClaimsList.jsx` with full implementation.
> Do not modify any other files.

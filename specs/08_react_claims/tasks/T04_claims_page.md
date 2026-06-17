# T04 — ClaimsPage Update + CSS

## Purpose
Replace the existing ClaimsPage stub with a full implementation
that combines ClaimForm and ClaimsList in one page.

## Depends On
T02 (ClaimForm), T03 (ClaimsList)

## Feature Scenarios Enabled
All scenarios (ClaimsPage is the container for the full claims UI)

## File to Replace

### `frontend/src/components/ClaimsPage.jsx` (REPLACE ENTIRE FILE)

```jsx
import { useState } from 'react'
import { removeToken } from '../utils/tokenStorage'
import ClaimForm from './ClaimForm'
import ClaimsList from './ClaimsList'

export default function ClaimsPage({ onLogout }) {
  /**
   * Props:
   *   onLogout — called after token removed (passed from App.jsx)
   *
   * State:
   *   refreshTrigger — number, starts at 0
   *                    incremented each time a claim is submitted
   *                    passed to ClaimsList to trigger a reload
   *
   * Layout (top to bottom):
   *   1. Header row: "myHealthPlan" heading + Logout button
   *   2. <ClaimForm onClaimSubmitted={handleClaimSubmitted} />
   *   3. <ClaimsList refreshTrigger={refreshTrigger} />
   *
   * handleClaimSubmitted:
   *   increment refreshTrigger by 1
   *
   * handleLogout:
   *   call removeToken() then onLogout()
   */
}
```

Rules:
- Wrap entire page in `<div className="page">`.
- Header row uses `<div className="page-header">`.
- Do not fetch claims here — ClaimsList handles that.
- Do not modify App.jsx — ClaimsPage already receives onLogout from it.

## CSS to Add to `frontend/src/App.css`
Append these classes (do not remove any existing styles):

```css
.page {
  max-width: 800px;
  margin: 2rem auto;
  padding: 0 1rem;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.page-header button {
  background: #e53e3e;
  padding: 0.5rem 1rem;
  font-size: 0.9rem;
}

.success {
  color: #276749;
  background: #c6f6d5;
  padding: 0.5rem;
  border-radius: 4px;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}

th, td {
  text-align: left;
  padding: 0.6rem 0.8rem;
  border-bottom: 1px solid #e2e8f0;
}

th {
  background: #f7fafc;
  font-weight: 600;
}

select {
  padding: 0.75rem;
  border: 1px solid #cbd5e0;
  border-radius: 4px;
  font-size: 1rem;
  width: 100%;
}
```

## Acceptance Criteria
- [ ] ClaimsPage renders ClaimForm and ClaimsList.
- [ ] Submitting a claim via ClaimForm triggers ClaimsList to reload.
- [ ] Logout button removes token and returns to login page.
- [ ] Page is readable with the new CSS classes.

## Agent Prompt
> Read `specs/08_react_claims/skill.md` for project conventions.
> Replace `frontend/src/components/ClaimsPage.jsx` with full implementation.
> Append the CSS classes to `frontend/src/App.css` — do not remove existing styles.
> Do not modify any other files.

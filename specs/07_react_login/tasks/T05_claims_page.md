# T05 — ClaimsPage Component

## Purpose
A simple protected page shown after login.
Displays a welcome message and a Logout button.

## Depends On
T02 (token storage)

## Feature Scenarios Enabled
- Scenario 2: Successful login → claims page with welcome message
- Scenario 4: Logout returns to login page

## File to Create

### `frontend/src/components/ClaimsPage.jsx`

```jsx
import { removeToken } from '../utils/tokenStorage'

export default function ClaimsPage({ onLogout }) {
  /**
   * Props:
   *   onLogout — callback called after token is removed
   *
   * On logout button click:
   *   1. Call removeToken()
   *   2. Call onLogout()
   */
}
```

UI requirements:
- A `<h1>` with text "Welcome to myHealthPlan"
- A `<p>` with text "Your claims will appear here."
- A `<button>` with text "Logout"

Rules:
- This component does NOT fetch any data — it is a stub.
- The component receives `onLogout` as a prop — never navigate directly.

## Acceptance Criteria
- [ ] Page renders heading and paragraph text.
- [ ] Clicking Logout calls `removeToken()` then `onLogout()`.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Create `frontend/src/components/ClaimsPage.jsx` with full implementation.
> Do not modify any other files.

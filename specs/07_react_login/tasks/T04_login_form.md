# T04 — LoginForm Component

## Purpose
The login form UI — email field, password field, Login button, and error message.

## Depends On
T02 (token storage), T03 (auth service)

## Feature Scenarios Enabled
- Scenario 1: Member sees the login form
- Scenario 2: Successful login
- Scenario 3: Wrong password shows error

## File to Create

### `frontend/src/components/LoginForm.jsx`

```jsx
import { useState } from 'react'
import { loginUser } from '../services/authService'
import { saveToken } from '../utils/tokenStorage'

export default function LoginForm({ onLoginSuccess }) {
  /**
   * Props:
   *   onLoginSuccess — callback function called after successful login
   *
   * State:
   *   email       — string, controlled input
   *   password    — string, controlled input
   *   error       — string, shown below the form on failure
   *   loading     — boolean, disables button while request is in flight
   *
   * On submit:
   *   1. Call loginUser(email, password)
   *   2. On success: saveToken(token), call onLoginSuccess()
   *   3. On failure: set error message
   */
}
```

UI requirements:
- A `<form>` with `onSubmit` handler
- `<input type="email">` for email — placeholder "Email"
- `<input type="password">` for password — placeholder "Password"
- `<button type="submit">` with text "Login" — disabled while loading
- A `<p>` tag showing the error message (only render if error is not empty)
- Clear the error when the user starts typing again

Rules:
- Use `useState` for all state — no external state library.
- Never store the password in state after submission.
- The component receives `onLoginSuccess` as a prop — never navigate directly.

## Acceptance Criteria
- [ ] Form renders with email, password fields and Login button.
- [ ] Successful login calls `onLoginSuccess`.
- [ ] Failed login shows the error message below the form.
- [ ] Button shows "Logging in..." and is disabled while the request is in flight.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Create `frontend/src/components/LoginForm.jsx` with full implementation.
> Do not modify any other files.

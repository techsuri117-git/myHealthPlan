# T06 — App Component + Styles

## Purpose
The root component that decides which page to show.
Uses conditional rendering instead of React Router — simpler for learning.

## Depends On
T02, T04, T05

## Feature Scenarios Enabled
All scenarios (App controls which page is visible)

## Files to Create / Modify

### `frontend/src/App.jsx`

```jsx
import { useState } from 'react'
import { isLoggedIn } from './utils/tokenStorage'
import LoginForm from './components/LoginForm'
import ClaimsPage from './components/ClaimsPage'

export default function App() {
  /**
   * State:
   *   loggedIn — boolean, initialized from isLoggedIn()
   *              (so page refresh keeps you logged in if token exists)
   *
   * Rendering logic:
   *   if loggedIn → show <ClaimsPage onLogout={handleLogout} />
   *   else        → show <LoginForm onLoginSuccess={handleLoginSuccess} />
   *
   * handleLoginSuccess → sets loggedIn to true
   * handleLogout       → sets loggedIn to false
   */
}
```

### `frontend/src/App.css`
Simple styles — just enough to center the form and make it readable:

```css
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: sans-serif;
  background: #f0f4f8;
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
}

.card {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  width: 100%;
  max-width: 400px;
}

h1 {
  margin-bottom: 1.5rem;
  color: #1a202c;
}

form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

input {
  padding: 0.75rem;
  border: 1px solid #cbd5e0;
  border-radius: 4px;
  font-size: 1rem;
}

button {
  padding: 0.75rem;
  background: #3182ce;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  cursor: pointer;
}

button:disabled {
  background: #90cdf4;
  cursor: not-allowed;
}

.error {
  color: #e53e3e;
  font-size: 0.9rem;
}

.claims {
  text-align: center;
}

.claims p {
  margin: 1rem 0 2rem;
  color: #4a5568;
}
```

Note: wrap the LoginForm and ClaimsPage content in a `<div className="card">` inside each component.

## Acceptance Criteria
- [ ] App shows LoginForm when no token exists.
- [ ] App shows ClaimsPage when token exists (even after page refresh).
- [ ] Successful login switches to ClaimsPage without page reload.
- [ ] Logout switches back to LoginForm.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Create `frontend/src/App.jsx` and `frontend/src/App.css` as specified.
> Also update LoginForm.jsx to wrap its content in `<div className="card">`.
> Also update ClaimsPage.jsx to wrap its content in `<div className="card claims">`.
> Do not modify any other files.

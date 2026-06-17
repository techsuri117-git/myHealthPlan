# T02 — Token Storage Utility

## Purpose
Simple helpers to save, read, and remove the JWT token from localStorage.
Keeps all token logic in one place.

## Depends On
T01 (scaffold)

## Feature Scenarios Enabled
- Scenario 2: Successful login (token saved after login)
- Scenario 4: Logout (token removed)

## File to Create

### `frontend/src/utils/tokenStorage.js`

```javascript
const TOKEN_KEY = 'myhealthplan_token'

export function saveToken(token) {
  // Save token to localStorage
}

export function getToken() {
  // Return token from localStorage, or null if not found
}

export function removeToken() {
  // Remove token from localStorage
}

export function isLoggedIn() {
  // Return true if a token exists, false otherwise
}
```

Rules:
- Use the constant `TOKEN_KEY` for the localStorage key — never hardcode the string elsewhere.
- All four functions must be exported.
- No console.log statements.

## Acceptance Criteria
- [ ] `saveToken("abc")` → `getToken()` returns `"abc"`.
- [ ] `removeToken()` → `getToken()` returns `null`.
- [ ] `isLoggedIn()` returns `false` when no token, `true` when token exists.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Create `frontend/src/utils/tokenStorage.js` with all four functions implemented.
> Do not modify any other files.

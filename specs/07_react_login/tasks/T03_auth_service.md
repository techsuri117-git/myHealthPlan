# T03 — Auth Service (API Calls)

## Purpose
Functions that call the FastAPI backend.
Keeps all fetch() logic in one place — components never call fetch() directly.

## Depends On
T01 (scaffold)

## Feature Scenarios Enabled
- Scenario 2: Successful login (calls POST /auth/login)
- Scenario 3: Wrong password (same call, different result)

## File to Create

### `frontend/src/services/authService.js`

```javascript
const API_URL = 'http://localhost:8000'

export async function loginUser(email, password) {
  /**
   * Call POST /auth/login on the FastAPI backend.
   * Returns the access_token string on success.
   * Throws an Error with the server message on failure.
   */
}
```

Implementation details for loginUser:
- Use `fetch()` with method POST, Content-Type application/json
- Body: `JSON.stringify({ email, password })`
- If response.ok → return `data.access_token`
- If not response.ok → throw `new Error(data.detail || "Login failed")`

Rules:
- `API_URL` must be a constant at the top — never hardcode the URL inside functions.
- No console.log statements.
- The function must be async and return a Promise.

## Acceptance Criteria
- [ ] `loginUser("jane@example.com", "secret")` returns a JWT string (when backend is running).
- [ ] `loginUser("jane@example.com", "wrong")` throws an Error with message `"Invalid credentials"`.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Create `frontend/src/services/authService.js` with `loginUser` implemented.
> Do not modify any other files.

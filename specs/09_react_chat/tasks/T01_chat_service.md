# T01 — Chat Service

## Purpose
Two fetch() functions that call the FastAPI chat endpoints.
Same pattern as the existing `authService.js` and `claimsService.js`.

## Depends On
Nothing (pure fetch calls)

## File to Create

### `frontend/src/services/chatService.js`

```javascript
import { getToken } from '../utils/tokenStorage'

const BASE = 'http://localhost:8000'

/**
 * Create a new chat session.
 * Returns { session_id, message } — message is the greeting.
 */
export async function createSession() {
  const res = await fetch(`${BASE}/chat/sessions`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${getToken()}` },
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({}))
    throw new Error(err.detail || 'Failed to create chat session')
  }
  return res.json()
}

/**
 * Send a message to an existing session.
 * Returns { session_id, message, chat_status }
 *   chat_status: "collecting" | "confirming" | "completed"
 */
export async function sendMessage(sessionId, content) {
  const res = await fetch(`${BASE}/chat/sessions/${sessionId}/messages`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${getToken()}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ content }),
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({}))
    throw new Error(err.detail || 'Failed to send message')
  }
  return res.json()
}
```

## Acceptance Criteria
- [ ] `createSession()` calls `POST /chat/sessions` with Bearer token.
- [ ] `sendMessage(sessionId, content)` calls `POST /chat/sessions/{id}/messages`.
- [ ] Both functions throw an Error with a readable message on non-200 response.
- [ ] Both functions use `getToken()` from tokenStorage for the Authorization header.

## Agent Prompt
> Read `specs/09_react_chat/skill.md` for project conventions.
> Create `frontend/src/services/chatService.js` exactly as specified.
> Do not modify any other files.

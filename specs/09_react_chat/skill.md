# Skill: Feature 09 — React Chat UI

## What You Are Building
A browser chat interface that lets the member talk to the AI chat agent
(Feature 03 backend). Messages appear as bubbles. The member types,
clicks Send, and the agent responds — exactly like a chat app.

## Goal
Learn React state management, useEffect for API calls on mount,
controlled inputs, and auto-scroll — all wired to the existing FastAPI chat endpoints.

## Source of Truth
- Feature spec: `features/09_react_chat.feature`
- Backend API: `POST /chat/sessions` and `POST /chat/sessions/{id}/messages`
- Do NOT add features not in the spec.

## Tech Stack
Same as existing React frontend — no new libraries.
| Concern | Tool |
|---------|------|
| Framework | React 18 (JSX) |
| Build tool | Vite (already configured) |
| API calls | fetch() — same pattern as existing services |
| Styling | Plain CSS — add to existing App.css |
| Language | JavaScript (no TypeScript) |

## Project Layout — New Files
```
frontend/src/
  services/
    chatService.js      ← fetch() calls to chat API endpoints (NEW)
  components/
    ChatMessage.jsx     ← single message bubble (user vs assistant) (NEW)
    ChatWindow.jsx      ← scrollable list of ChatMessage components (NEW)
    ChatPage.jsx        ← session management + input form (NEW)
```

## Existing Files to Update
- `frontend/src/App.jsx` — add nav tabs (My Claims | Chat Assistant) and render ChatPage
- `frontend/src/App.css` — add chat styles

## Backend API (already running at http://localhost:8000)
```
POST /chat/sessions
Headers: Authorization: Bearer <token>
Response: { "session_id": "sess-abc123", "message": "Hi Jane! I'm your claim assistant..." }

POST /chat/sessions/{session_id}/messages
Headers: Authorization: Bearer <token>, Content-Type: application/json
Body: { "content": "I saw Dr. Smith..." }
Response: { "session_id": "...", "message": "...", "chat_status": "collecting|confirming|completed" }
```

## Coding Conventions (same as Features 07/08)
- React functional components + useState/useEffect only.
- No class components, no Redux, no React Router.
- fetch() for API calls — same pattern as authService.js and claimsService.js.
- getToken() from `../utils/tokenStorage` for the JWT header.
- Keep CSS minimal — just enough to make bubbles readable.
- User messages on the RIGHT (blue). Assistant messages on the LEFT (grey).
- Auto-scroll to the latest message after each response.

## What the Agent Must NOT Do
- Do not use TypeScript.
- Do not install any new npm packages.
- Do not use React Router — use conditional rendering in App.jsx.
- Do not use any CSS framework.
- Do not add voice input, file upload, or any feature not in the spec.

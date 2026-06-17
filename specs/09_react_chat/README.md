# Spec: Feature 09 — React Chat UI

## What Gets Built
A browser chat interface wired to the Feature 03 AI chat backend.
Members can talk to the agent in natural language to submit claims
without touching Swagger or any form.

## UI Flow
```
Login page
    ↓ (login success)
Nav bar: [My Claims] [Chat Assistant] [Logout]
    ↓ (click Chat Assistant)
Chat page
    ↓ (session created automatically)
Greeting message appears
    ↓ (member types and sends messages)
Bubbles appear — user on right (blue), agent on left (grey)
    ↓ (agent collects all fields → shows summary → member says Yes)
"Claim submitted!" banner — input disabled
```

## Task Dependency Order
```
T01 (chatService.js)
  │
  └── T02 (ChatMessage.jsx — bubble component)
        │
        └── T03 (ChatWindow.jsx — scrollable list)
              │
              └── T04 (ChatPage.jsx — session + input form)
                    │
                    └── T05 (App.jsx — nav bar + page routing)
```

## Files Created / Modified
| Task | File | Action |
|------|------|--------|
| T01 | `frontend/src/services/chatService.js` | Create |
| T02 | `frontend/src/components/ChatMessage.jsx` | Create |
| T02 | `frontend/src/App.css` | Append CSS |
| T03 | `frontend/src/components/ChatWindow.jsx` | Create |
| T03 | `frontend/src/App.css` | Append CSS |
| T04 | `frontend/src/components/ChatPage.jsx` | Create |
| T04 | `frontend/src/App.css` | Append CSS |
| T05 | `frontend/src/App.jsx` | Replace |
| T05 | `frontend/src/App.css` | Append CSS |

## Run the Pipeline
```bash
python run_pipeline_react_chat.py
```

## Verify
```bash
cd frontend && npm run dev
# Open http://localhost:5173
# Login → click "Chat Assistant" → start chatting
```

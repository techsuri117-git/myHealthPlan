# T04 — ChatPage Component

## Purpose
The main chat page. Manages the session lifecycle and message state.
Creates a session on mount, handles user input, and updates the message list.

## Depends On
T01 (chatService), T02 (ChatMessage), T03 (ChatWindow)

## State
| State variable | Type | Purpose |
|----------------|------|---------|
| `sessionId` | string\|null | The active session ID from the backend |
| `messages` | array | Full conversation history `[{role, content}]` |
| `input` | string | Controlled input — what the user is typing |
| `loading` | boolean | True while waiting for agent response |
| `chatStatus` | string | "collecting" \| "confirming" \| "completed" |
| `error` | string | Error message shown to the user |

## File to Create

### `frontend/src/components/ChatPage.jsx`

```jsx
import { useState, useEffect } from 'react'
import { createSession, sendMessage } from '../services/chatService'
import ChatWindow from './ChatWindow'

/**
 * ChatPage manages the full chat session.
 *
 * On mount: calls createSession() → stores session_id, adds greeting to messages.
 * On send:  appends user message, calls sendMessage(), appends agent reply.
 * Disables input when chat_status is "completed".
 */
export default function ChatPage() {
  const [sessionId,  setSessionId]  = useState(null)
  const [messages,   setMessages]   = useState([])
  const [input,      setInput]      = useState('')
  const [loading,    setLoading]    = useState(false)
  const [chatStatus, setChatStatus] = useState('collecting')
  const [error,      setError]      = useState('')

  // Create a new session when the page first loads
  useEffect(() => {
    createSession()
      .then(data => {
        setSessionId(data.session_id)
        setMessages([{ role: 'assistant', content: data.message }])
      })
      .catch(err => setError(err.message || 'Could not start chat session.'))
  }, [])

  async function handleSend(e) {
    e.preventDefault()
    if (!input.trim() || loading || !sessionId) return

    const userText = input.trim()
    setInput('')
    setError('')

    // Add the user's message to the history immediately (optimistic)
    setMessages(prev => [...prev, { role: 'user', content: userText }])
    setLoading(true)

    try {
      const data = await sendMessage(sessionId, userText)
      setMessages(prev => [...prev, { role: 'assistant', content: data.message }])
      setChatStatus(data.chat_status)
    } catch (err) {
      setError(err.message || 'Failed to send message. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const isDone = chatStatus === 'completed'

  return (
    <div className="chat-page">
      <h2>Chat Assistant</h2>
      <p className="chat-subtitle">
        Describe your claim in plain English — I'll collect the details and submit it for you.
      </p>

      {isDone && (
        <p className="success">
          Claim submitted! Check My Claims to see it. Start a new session to submit another.
        </p>
      )}

      <ChatWindow messages={messages} />

      {loading && <p className="chat-typing">Agent is typing…</p>}
      {error   && <p className="error">{error}</p>}

      <form onSubmit={handleSend} className="chat-input-form">
        <input
          type="text"
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder={isDone ? 'Claim submitted — start a new session' : 'Type a message…'}
          disabled={loading || isDone}
          autoFocus
        />
        <button type="submit" disabled={loading || !input.trim() || isDone}>
          {loading ? 'Sending…' : 'Send'}
        </button>
      </form>
    </div>
  )
}
```

### CSS to add to `frontend/src/App.css`

```css
/* ── Chat page layout ─────────────────────────────────── */
.chat-page {
  max-width: 700px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 16px;
}

.chat-subtitle {
  color: #666;
  font-size: 0.9rem;
  margin: 0;
}

.chat-typing {
  color: #999;
  font-size: 0.85rem;
  font-style: italic;
  margin: 0;
}

/* ── Chat input form ──────────────────────────────────── */
.chat-input-form {
  display: flex;
  gap: 8px;
}

.chat-input-form input {
  flex: 1;
  padding: 10px 14px;
  border: 1px solid #ccc;
  border-radius: 22px;
  font-size: 1rem;
  outline: none;
}

.chat-input-form input:focus {
  border-color: #0b93f6;
}

.chat-input-form button {
  padding: 10px 20px;
  background: #0b93f6;
  color: white;
  border: none;
  border-radius: 22px;
  font-size: 1rem;
  cursor: pointer;
}

.chat-input-form button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
```

## Acceptance Criteria
- [ ] On mount, `createSession()` is called and the greeting appears.
- [ ] Typing in the input and clicking Send appends user message and agent reply.
- [ ] `loading` state shows "Sending…" on the button.
- [ ] Input and Send button are disabled when `chatStatus === "completed"`.
- [ ] Error message is shown if `sendMessage()` throws.

## Agent Prompt
> Read `specs/09_react_chat/skill.md` for project conventions.
> Create `frontend/src/components/ChatPage.jsx` exactly as specified.
> Add the CSS blocks to the bottom of `frontend/src/App.css`.
> Do not modify any other files.

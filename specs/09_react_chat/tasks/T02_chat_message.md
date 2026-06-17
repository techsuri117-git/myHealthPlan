# T02 — ChatMessage Component

## Purpose
A single message bubble. User messages appear on the RIGHT (blue).
Assistant messages appear on the LEFT (grey).
This is the smallest visual unit in the chat UI.

## Depends On
T01 (none — pure presentational component)

## File to Create

### `frontend/src/components/ChatMessage.jsx`

```jsx
/**
 * Props:
 *   role    — "user" | "assistant"
 *   content — the message text string
 *
 * Renders a div with className "chat-message user" or "chat-message assistant".
 * CSS handles alignment and color (defined in App.css).
 */
export default function ChatMessage({ role, content }) {
  return (
    <div className={`chat-message ${role}`}>
      <p>{content}</p>
    </div>
  )
}
```

### CSS to add to `frontend/src/App.css`

```css
/* ── Chat message bubbles ─────────────────────────────── */
.chat-message {
  display: flex;
  margin: 8px 0;
}

.chat-message p {
  max-width: 70%;
  padding: 10px 14px;
  border-radius: 18px;
  margin: 0;
  line-height: 1.4;
  white-space: pre-wrap;
}

/* User message — right-aligned, blue */
.chat-message.user {
  justify-content: flex-end;
}
.chat-message.user p {
  background-color: #0b93f6;
  color: white;
  border-bottom-right-radius: 4px;
}

/* Assistant message — left-aligned, grey */
.chat-message.assistant {
  justify-content: flex-start;
}
.chat-message.assistant p {
  background-color: #e5e5ea;
  color: #1c1c1e;
  border-bottom-left-radius: 4px;
}
```

## Acceptance Criteria
- [ ] `<ChatMessage role="user" content="Hello" />` renders with class `chat-message user`.
- [ ] `<ChatMessage role="assistant" content="Hi!" />` renders with class `chat-message assistant`.
- [ ] The component takes exactly two props: `role` and `content`.

## Agent Prompt
> Read `specs/09_react_chat/skill.md` for project conventions.
> Create `frontend/src/components/ChatMessage.jsx` exactly as specified.
> Add the CSS block to the bottom of `frontend/src/App.css`.
> Do not modify any other files.

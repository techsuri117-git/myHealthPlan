# T03 — ChatWindow Component

## Purpose
Scrollable container that renders the full message history.
Automatically scrolls to the latest message whenever a new one arrives.

## Depends On
T02 (ChatMessage)

## Key Concept: useRef + useEffect for auto-scroll
```jsx
const bottomRef = useRef(null)

useEffect(() => {
  bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
}, [messages])   // runs every time messages array changes
```
`useRef` creates a reference to a DOM element without causing a re-render.
`scrollIntoView` scrolls the page so that element is visible.

## File to Create

### `frontend/src/components/ChatWindow.jsx`

```jsx
import { useEffect, useRef } from 'react'
import ChatMessage from './ChatMessage'

/**
 * Props:
 *   messages — array of { role: "user"|"assistant", content: string }
 *
 * Renders a scrollable div containing one ChatMessage per entry.
 * Auto-scrolls to the bottom whenever messages changes.
 */
export default function ChatWindow({ messages }) {
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  return (
    <div className="chat-window">
      {messages.map((msg, index) => (
        <ChatMessage key={index} role={msg.role} content={msg.content} />
      ))}
      {/* Invisible anchor at the bottom — scrolled into view on each update */}
      <div ref={bottomRef} />
    </div>
  )
}
```

### CSS to add to `frontend/src/App.css`

```css
/* ── Chat window (scrollable message area) ────────────── */
.chat-window {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  background: #fff;
  border: 1px solid #ddd;
  border-radius: 8px;
  min-height: 300px;
  max-height: 450px;
}
```

## Acceptance Criteria
- [ ] `<ChatWindow messages={[]} />` renders without error.
- [ ] Each message object in the array is rendered as a `<ChatMessage>`.
- [ ] A `useEffect` that depends on `messages` handles the auto-scroll.

## Agent Prompt
> Read `specs/09_react_chat/skill.md` for project conventions.
> Create `frontend/src/components/ChatWindow.jsx` exactly as specified.
> Add the CSS block to the bottom of `frontend/src/App.css`.
> Do not modify any other files.

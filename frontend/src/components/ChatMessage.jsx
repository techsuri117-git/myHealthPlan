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

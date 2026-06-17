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

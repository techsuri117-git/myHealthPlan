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
          className="chat-input"
          type="text"
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder={isDone ? 'Claim submitted — start a new session' : 'Type a message…'}
          disabled={loading || isDone}
          autoFocus
        />
        <button className="chat-send-btn" type="submit" disabled={loading || !input.trim() || isDone}>
          {loading ? 'Sending…' : 'Send'}
        </button>
      </form>
    </div>
  )
}

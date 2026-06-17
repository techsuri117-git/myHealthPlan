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

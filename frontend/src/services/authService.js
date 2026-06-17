const API_URL = 'http://localhost:8000'

export async function loginUser(email, password) {
  const response = await fetch(`${API_URL}/auth/login`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ email, password }),
  })

  const data = await response.json()

  if (response.ok) {
    return data.access_token
  }

  throw new Error(data.detail || 'Login failed')
}

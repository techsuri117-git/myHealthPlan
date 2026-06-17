import { getToken } from '../utils/tokenStorage'

const API_URL = 'http://localhost:8000'

export async function submitClaim(claimData) {
  const token = getToken()
  const response = await fetch(`${API_URL}/claims`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
    body: JSON.stringify(claimData),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Submission failed')
  }

  return data
}

export async function fetchClaims() {
  const token = getToken()
  const response = await fetch(`${API_URL}/claims`, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Failed to load claims')
  }

  return data.claims
}

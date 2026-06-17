import { useState } from 'react'
import { removeToken } from '../utils/tokenStorage'
import ClaimForm from './ClaimForm'
import ClaimsList from './ClaimsList'

export default function ClaimsPage({ onLogout }) {
  const [refreshTrigger, setRefreshTrigger] = useState(0)

  function handleClaimSubmitted() {
    setRefreshTrigger((prev) => prev + 1)
  }

  function handleLogout() {
    removeToken()
    onLogout()
  }

  return (
    <div className="page">
      <div className="page-header">
        <h1>myHealthPlan</h1>
        <button onClick={handleLogout}>Logout</button>
      </div>
      <ClaimForm onClaimSubmitted={handleClaimSubmitted} />
      <ClaimsList refreshTrigger={refreshTrigger} />
    </div>
  )
}

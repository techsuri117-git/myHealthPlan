import { useState, useEffect } from 'react'
import { fetchClaims } from '../services/claimsService'

export default function ClaimsList({ refreshTrigger }) {
  const [claims, setClaims] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    setLoading(true)
    setError('')

    fetchClaims()
      .then((data) => {
        setClaims(data.claims || [])
      })
      .catch((err) => {
        setError(err.message || 'Failed to load claims.')
      })
      .finally(() => {
        setLoading(false)
      })
  }, [refreshTrigger])

  return (
    <div className="claims-list">
      <h2>My Claims</h2>

      {loading && <p>Loading claims...</p>}

      {!loading && error && (
        <p className="error">{error}</p>
      )}

      {!loading && !error && claims.length === 0 && (
        <p>No claims submitted yet.</p>
      )}

      {!loading && !error && claims.length > 0 && (
        <table className="claims-table">
          <thead>
            <tr>
              <th>Claim ID</th>
              <th>Type</th>
              <th>Date of Service</th>
              <th>Provider</th>
              <th>Amount</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {claims.map((claim) => (
              <tr key={claim.claim_id}>
                <td>{claim.claim_id}</td>
                <td>{claim.claim_type}</td>
                <td>{claim.date_of_service}</td>
                <td>{claim.provider_name}</td>
                <td>${Number(claim.billed_amount).toFixed(2)}</td>
                <td>{claim.status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}

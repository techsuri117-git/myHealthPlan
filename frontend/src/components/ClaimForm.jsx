import { useState } from 'react'
import { submitClaim } from '../services/claimsService'

const INITIAL_FORM = {
  claim_type: 'Medical',
  date_of_service: '',
  provider_name: '',
  billed_amount: '',
}

export default function ClaimForm({ onClaimSubmitted }) {
  const [form, setForm] = useState(INITIAL_FORM)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [loading, setLoading] = useState(false)

  function handleChange(e) {
    setError('')
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setLoading(true)
    setError('')
    setSuccess('')

    try {
      const payload = {
        ...form,
        billed_amount: parseFloat(form.billed_amount),
      }
      const claim = await submitClaim(payload)
      setSuccess(`Claim submitted! ID: ${claim.claim_id}`)
      setForm(INITIAL_FORM)
      if (onClaimSubmitted) {
        onClaimSubmitted(claim)
      }
    } catch (err) {
      setError(err.message || 'Failed to submit claim. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="claim-form-container">
      <h2>Submit a Claim</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <select
            name="claim_type"
            value={form.claim_type}
            onChange={handleChange}
            required
          >
            <option value="Medical">Medical</option>
            <option value="Dental">Dental</option>
            <option value="Vision">Vision</option>
            <option value="Pharmacy">Pharmacy</option>
          </select>
        </div>

        <div className="form-group">
          <input
            type="date"
            name="date_of_service"
            value={form.date_of_service}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <input
            type="text"
            name="provider_name"
            value={form.provider_name}
            onChange={handleChange}
            placeholder="Provider Name"
            required
          />
        </div>

        <div className="form-group">
          <input
            type="number"
            name="billed_amount"
            value={form.billed_amount}
            onChange={handleChange}
            placeholder="Amount ($)"
            min="0"
            step="0.01"
            required
          />
        </div>

        <button type="submit" disabled={loading}>
          {loading ? 'Submitting...' : 'Submit Claim'}
        </button>

        {success && <p className="success">{success}</p>}
        {error && <p className="error">{error}</p>}
      </form>
    </div>
  )
}

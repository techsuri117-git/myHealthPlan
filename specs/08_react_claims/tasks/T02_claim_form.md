# T02 — ClaimForm Component

## Purpose
A form with 4 fields that submits a new claim to the FastAPI backend.
Shows success message with claim ID after submission.

## Depends On
T01 (claimsService)

## Feature Scenarios Enabled
- Scenario 1: Member submits a valid claim → sees claim ID
- Scenario 2: Missing fields → browser validation prevents submission

## File to Create

### `frontend/src/components/ClaimForm.jsx`

```jsx
import { useState } from 'react'
import { submitClaim } from '../services/claimsService'

export default function ClaimForm({ onClaimSubmitted }) {
  /**
   * Props:
   *   onClaimSubmitted — callback called after successful submission
   *                      receives the new claim object as argument
   *
   * State:
   *   form     — object with 4 fields: claim_type, date_of_service,
   *              provider_name, billed_amount
   *   error    — string, shown on failure
   *   success  — string, shown on success (the new claim_id)
   *   loading  — boolean, disables button during request
   *
   * On submit:
   *   1. Call submitClaim(form)
   *   2. On success: set success message, reset form, call onClaimSubmitted(claim)
   *   3. On failure: set error message
   */
}
```

UI requirements:
- `<h2>` with text "Submit a Claim"
- Four inputs:
  - `<select>` for `claim_type` with options: Medical, Dental, Vision, Pharmacy
  - `<input type="date">` for `date_of_service`
  - `<input type="text">` for `provider_name` — placeholder "Provider Name"
  - `<input type="number">` for `billed_amount` — placeholder "Amount ($)" — min="0" step="0.01"
- All fields are required (use `required` attribute)
- `<button type="submit">` — shows "Submitting..." when loading, disabled when loading
- A `<p className="success">` showing "Claim submitted! ID: CLM-XXXXXXXX" on success
- A `<p className="error">` showing error message on failure
- Reset the form fields after successful submission

Rules:
- Use a single `form` state object, update with spread: `setForm({...form, field: value})`
- billed_amount must be sent as a number (use `parseFloat`), not a string
- Clear error when user starts typing

## Acceptance Criteria
- [ ] All 4 fields render correctly with correct input types.
- [ ] Submit button is disabled while loading.
- [ ] Success message shows the claim_id after submission.
- [ ] Form resets to empty after successful submission.
- [ ] Error message shows on failed submission.

## Agent Prompt
> Read `specs/08_react_claims/skill.md` for project conventions.
> Create `frontend/src/components/ClaimForm.jsx` with full implementation.
> Do not modify any other files.

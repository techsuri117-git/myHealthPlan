# T01 — Claims API Service

## Purpose
fetch() calls to the FastAPI claims endpoints.
All API logic in one place — components never call fetch() directly.

## Depends On
None — no dependencies.

## Feature Scenarios Enabled
- Scenario 1: Submit valid claim (calls POST /claims)
- Scenario 3: View submitted claims (calls GET /claims)

## File to Create

### `frontend/src/services/claimsService.js`

```javascript
import { getToken } from '../utils/tokenStorage'

const API_URL = 'http://localhost:8000'

export async function submitClaim(claimData) {
  /**
   * POST /claims with the claim form data.
   * claimData = { claim_type, date_of_service, provider_name, billed_amount }
   * Returns the created claim object on success.
   * Throws Error with server message on failure.
   */
}

export async function fetchClaims() {
  /**
   * GET /claims — returns the member's claims list.
   * Returns array of claim objects on success.
   * Throws Error with server message on failure.
   */
}
```

Implementation details:
- Both functions must read the token using `getToken()` and send it as:
  `Authorization: Bearer <token>`
- `submitClaim`: method POST, Content-Type application/json, body = JSON.stringify(claimData)
  - On success (201): return the full response JSON
  - On failure: throw `new Error(data.detail || "Submission failed")`
- `fetchClaims`: method GET
  - On success (200): return `data.claims` (the array, not the full response)
  - On failure: throw `new Error(data.detail || "Failed to load claims")`

Rules:
- `API_URL` must be a constant at the top.
- No console.log statements.

## Acceptance Criteria
- [ ] `submitClaim({...})` sends POST with Authorization header and JSON body.
- [ ] `fetchClaims()` sends GET with Authorization header and returns the claims array.

## Agent Prompt
> Read `specs/08_react_claims/skill.md` for project conventions.
> Create `frontend/src/services/claimsService.js` with both functions fully implemented.
> Do not modify any other files.

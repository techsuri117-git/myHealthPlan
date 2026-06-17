# Skill: React Claim Form — Agent Context

## What You Are Building
Add claim submission and viewing to the existing React app.
Members can fill in a form, submit a claim, and see their claims list —
all within the ClaimsPage that already shows after login.

## Goal
Simple. Keep the same patterns already used in the login feature.
No new libraries. Extend what exists, don't rewrite it.

## Source of Truth
- Feature spec: `features/02_submit_claim_webform.feature`
- Do NOT add fields, pages, or features not in the spec.

## Existing Files (DO NOT BREAK THESE)
```
frontend/src/
  App.jsx                  ← controls login vs claims page — do not change
  App.css                  ← styles — only add, never remove existing styles
  utils/tokenStorage.js    ← getToken(), saveToken(), removeToken()
  services/authService.js  ← loginUser() — do not change
  components/LoginForm.jsx ← login form — do not change
```

## New Files to Create
```
frontend/src/
  services/
    claimsService.js        ← fetch() calls for POST /claims and GET /claims
  components/
    ClaimForm.jsx           ← form with 4 fields to submit a claim
    ClaimsList.jsx          ← shows list of submitted claims
```

## File to Replace
```
frontend/src/components/ClaimsPage.jsx  ← replace stub with real implementation
                                           uses ClaimForm + ClaimsList
```

## Tech Stack (same as login feature)
| Concern        | Tool                         |
|---------------|------------------------------|
| Framework     | React 18 (JSX)               |
| API calls     | fetch() with Bearer token    |
| Token storage | getToken() from tokenStorage |
| Styling       | Plain CSS in App.css         |
| Language      | JavaScript (no TypeScript)   |

## Backend API (already running on port 8000)
```
POST http://localhost:8000/claims
Header: Authorization: Bearer <token>
Body: {
  "claim_type": "Medical",
  "date_of_service": "2026-05-20",
  "provider_name": "Dr. Sarah Williams",
  "billed_amount": 250.00
}
Response 201: { "claim_id": "CLM-XXXXXXXX", "status": "Pending Review", ... }

GET http://localhost:8000/claims
Header: Authorization: Bearer <token>
Response 200: { "claims": [...], "total": N }
```

## Coding Conventions
- Functional components with useState only.
- No class components, no Redux, no React Router.
- fetch() for all API calls — no axios.
- Pass data via props — no global state.
- CSS: add new classes to App.css, never remove existing ones.

## What the Agent Must NOT Do
- Do not modify App.jsx, LoginForm.jsx, authService.js, tokenStorage.js.
- Do not install new npm packages.
- Do not use TypeScript or any UI framework.
- Do not add fields beyond the 4 in the claim form.

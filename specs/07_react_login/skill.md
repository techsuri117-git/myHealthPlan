# Skill: React Login Page — Agent Context

## What You Are Building
A simple React frontend that shows a login form and connects to the
FastAPI backend at http://localhost:8000.

## Goal
Keep it simple. This is for learning React + FastAPI integration.
No TypeScript, no Redux, no CSS frameworks, no React Router.

## Source of Truth
- Feature spec: `features/07_react_login.feature`
- Do NOT add pages, components, or features not covered by the spec.

## Tech Stack
| Concern        | Tool                        |
|---------------|-----------------------------|
| Framework     | React 18 (JSX)              |
| Build tool    | Vite                        |
| API calls     | fetch() — built into browser |
| Token storage | localStorage                |
| Styling       | Plain CSS (one file)        |
| Language      | JavaScript (no TypeScript)  |

## Project Layout You Must Follow
```
frontend/
  index.html
  package.json
  vite.config.js
  src/
    main.jsx          ← React entry point
    App.jsx           ← root component, controls which page shows
    utils/
      tokenStorage.js ← save/get/remove token from localStorage
    services/
      authService.js  ← fetch() calls to FastAPI
    components/
      LoginForm.jsx   ← email + password form
      ClaimsPage.jsx  ← simple protected page after login
    App.css           ← all styles in one file, keep minimal
```

## Coding Conventions
- Use React functional components and useState hooks only.
- No class components.
- No external UI libraries (no Material UI, no Tailwind).
- Use fetch() for API calls — no axios.
- All components receive data via props — no global state library.
- Keep CSS minimal — just enough to make it readable.

## Backend API (already running)
```
POST http://localhost:8000/auth/login
Body: { "email": "...", "password": "..." }
Response: { "access_token": "...", "token_type": "bearer" }

GET http://localhost:8000/claims
Header: Authorization: Bearer <token>
```

## What the Agent Must NOT Do
- Do not use TypeScript.
- Do not install React Router — use conditional rendering in App.jsx.
- Do not use any CSS framework.
- Do not add pages not in the feature spec.
- Do not use class components or lifecycle methods.

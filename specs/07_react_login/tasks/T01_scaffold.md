# T01 — React Project Scaffold

## Purpose
Create the Vite + React project structure and config files.
This is the foundation all other tasks build on.

## Depends On
None — always first.

## Feature Scenarios Enabled
All (prerequisite)

## Files to Create

### `frontend/package.json`
```json
{
  "name": "myhealthplan-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.0.0",
    "vite": "^5.0.0"
  }
}
```

### `frontend/vite.config.js`
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173
  }
})
```

### `frontend/index.html`
```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>myHealthPlan</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

### `frontend/src/main.jsx`
```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './App.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
```

### Empty placeholder files (agent creates these, content added in later tasks)
- `frontend/src/App.jsx` — empty for now
- `frontend/src/App.css` — empty for now
- `frontend/src/utils/tokenStorage.js` — empty for now
- `frontend/src/services/authService.js` — empty for now
- `frontend/src/components/LoginForm.jsx` — empty for now
- `frontend/src/components/ClaimsPage.jsx` — empty for now

## Acceptance Criteria
- [ ] `cd frontend && npm install && npm run dev` starts Vite on port 5173.
- [ ] Browser shows the app without errors.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Create all files listed in T01 exactly as specified.
> For placeholder files write a single comment: // TODO: implemented in later task
> Do not add any logic beyond what is listed.

# T05 — Update App.jsx (Navigation + ChatPage)

## Purpose
Add a navigation bar so the member can switch between
"My Claims" and "Chat Assistant" after logging in.
Wire in the new ChatPage component.

## Depends On
T01–T04

## Current App.jsx behaviour
Shows LoginForm when not logged in, ClaimsPage when logged in.
No navigation between pages.

## New App.jsx behaviour
After login, shows a nav bar with two tabs:
- **My Claims** → renders existing `<ClaimsPage />`
- **Chat Assistant** → renders new `<ChatPage />`

## File to Modify

### `frontend/src/App.jsx` — complete replacement

```jsx
import { useState } from 'react'
import { isLoggedIn } from './utils/tokenStorage'
import LoginForm  from './components/LoginForm'
import ClaimsPage from './components/ClaimsPage'
import ChatPage   from './components/ChatPage'
import './App.css'

export default function App() {
  const [loggedIn,     setLoggedIn]     = useState(isLoggedIn())
  const [currentPage,  setCurrentPage]  = useState('claims')

  function handleLoginSuccess() {
    setLoggedIn(true)
    setCurrentPage('claims')
  }

  function handleLogout() {
    setLoggedIn(false)
    setCurrentPage('claims')
  }

  if (!loggedIn) {
    return <LoginForm onLoginSuccess={handleLoginSuccess} />
  }

  return (
    <div className="app-shell">
      <nav className="main-nav">
        <span className="nav-brand">myHealthPlan</span>
        <div className="nav-tabs">
          <button
            className={currentPage === 'claims' ? 'nav-tab active' : 'nav-tab'}
            onClick={() => setCurrentPage('claims')}
          >
            My Claims
          </button>
          <button
            className={currentPage === 'chat' ? 'nav-tab active' : 'nav-tab'}
            onClick={() => setCurrentPage('chat')}
          >
            Chat Assistant
          </button>
        </div>
        <button className="nav-logout" onClick={handleLogout}>
          Logout
        </button>
      </nav>

      <main className="app-main">
        {currentPage === 'claims'
          ? <ClaimsPage onLogout={handleLogout} />
          : <ChatPage />
        }
      </main>
    </div>
  )
}
```

### CSS to add to `frontend/src/App.css`

```css
/* ── App shell ────────────────────────────────────────── */
.app-shell {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-main {
  flex: 1;
  padding: 24px 16px;
}

/* ── Navigation bar ───────────────────────────────────── */
.main-nav {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 12px 24px;
  background: #1a1a2e;
  color: white;
}

.nav-brand {
  font-weight: bold;
  font-size: 1.1rem;
  margin-right: auto;
}

.nav-tabs {
  display: flex;
  gap: 8px;
}

.nav-tab {
  padding: 8px 16px;
  border: 1px solid rgba(255,255,255,0.3);
  border-radius: 6px;
  background: transparent;
  color: white;
  cursor: pointer;
  font-size: 0.9rem;
}

.nav-tab.active {
  background: #0b93f6;
  border-color: #0b93f6;
}

.nav-logout {
  padding: 8px 16px;
  background: transparent;
  border: 1px solid rgba(255,255,255,0.3);
  border-radius: 6px;
  color: white;
  cursor: pointer;
  font-size: 0.9rem;
}

.nav-logout:hover {
  background: rgba(255,255,255,0.1);
}
```

## Acceptance Criteria
- [ ] After login, a nav bar appears with "My Claims" and "Chat Assistant" tabs.
- [ ] Clicking "My Claims" shows the ClaimsPage.
- [ ] Clicking "Chat Assistant" shows the ChatPage.
- [ ] Clicking "Logout" returns to the login form.
- [ ] Active tab is visually highlighted.

## Agent Prompt
> Read `specs/09_react_chat/skill.md` for project conventions.
> Replace the entire content of `frontend/src/App.jsx` with the code above.
> Add the CSS blocks to the bottom of `frontend/src/App.css`.
> Do not modify any other files.

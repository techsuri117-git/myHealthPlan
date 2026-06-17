import { useState } from 'react'
import { isLoggedIn, removeToken } from './utils/tokenStorage'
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
    removeToken()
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

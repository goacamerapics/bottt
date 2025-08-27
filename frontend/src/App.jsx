import React, { useEffect, useRef, useState } from 'react'
import './App.css'

const API_BASE = import.meta.env.VITE_API_BASE || 'https://work-1-idzdvfieczqnvaxr.prod-runtime.all-hands.dev'

function useSession() {
  const [sessionId, setSessionId] = useState(localStorage.getItem('session_id') || '')

  useEffect(() => {
    async function ensureSession() {
      if (!sessionId) {
        const res = await fetch(`${API_BASE}/session`, { method: 'POST' })
        const data = await res.json()
        setSessionId(data.session_id)
        localStorage.setItem('session_id', data.session_id)
      }
    }
    ensureSession()
  }, [sessionId])

  return [sessionId, setSessionId]
}

export default function App() {
  const [sessionId] = useSession()
  const [age, setAge] = useState(localStorage.getItem('age') || '')
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([])
  const [uploading, setUploading] = useState(false)
  const [loading, setLoading] = useState(false)
  const fileInput = useRef(null)

  useEffect(() => {
    localStorage.setItem('age', age)
  }, [age])

  async function onUpload(e) {
    const file = e.target.files?.[0]
    if (!file) return
    setUploading(true)
    try {
      const form = new FormData()
      form.append('file', file)
      form.append('session_id', sessionId)
      const res = await fetch(`${API_BASE}/upload`, { method: 'POST', body: form })
      if (!res.ok) throw new Error('Upload failed')
      const data = await res.json()
      setMessages(m => [{ role: 'system', text: `Indexed ${data.pages} page(s) from ${file.name}` }, ...m])
    } catch (err) {
      console.error(err)
      alert('Upload failed')
    } finally {
      setUploading(false)
      if (fileInput.current) fileInput.current.value = ''
    }
  }

  async function onAsk(e) {
    e.preventDefault()
    if (!question.trim()) return
    const q = question
    setQuestion('')
    setMessages(m => [{ role: 'user', text: q }, ...m])
    setLoading(true)
    try {
      const res = await fetch(`${API_BASE}/query`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: q, session_id: sessionId, age: age ? Number(age) : null }),
      })
      const data = await res.json()
      const sources = data.sources?.map(s => `• ${s.source_id} (score ${s.score.toFixed(2)})`).join('\n')
      const text = `${data.answer}${sources ? '\n\nSources:\n' + sources : ''}\n\nDisclaimer: ${data.disclaimer}`
      setMessages(m => [{ role: 'assistant', text }, ...m])
    } catch (err) {
      console.error(err)
      alert('Query failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="header-content">
          <div className="logo-section">
            <div className="logo">🏥</div>
            <div>
              <h1 className="app-title">Healthcare AI Assistant</h1>
              <p className="app-subtitle">Upload medical documents and get AI-powered insights</p>
            </div>
          </div>
          <div className="session-info">
            <span className="session-id">Session: {sessionId ? sessionId.slice(0, 8) + '...' : 'Loading...'}</span>
          </div>
        </div>
      </header>

      <div className="main-content">
        <div className="disclaimer-banner">
          <div className="disclaimer-icon">⚠️</div>
          <div className="disclaimer-text">
            <strong>Medical Disclaimer:</strong> This tool is for informational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment.
          </div>
        </div>

        <div className="controls-section">
          <div className="patient-info">
            <label htmlFor="age-input" className="input-label">
              <span className="label-icon">👤</span>
              Patient Age
            </label>
            <input
              id="age-input"
              type="number"
              min="0"
              max="120"
              placeholder="Enter age"
              value={age}
              onChange={e => setAge(e.target.value)}
              className="age-input"
            />
          </div>

          <div className="upload-section">
            <label htmlFor="file-input" className="upload-label">
              <span className="upload-icon">📄</span>
              Upload Medical Document
            </label>
            <div className="upload-container">
              <input 
                id="file-input"
                type="file" 
                accept="application/pdf" 
                onChange={onUpload} 
                ref={fileInput} 
                disabled={!sessionId || uploading}
                className="file-input"
              />
              <div className="upload-status">
                {uploading ? (
                  <div className="uploading">
                    <div className="spinner"></div>
                    Processing document...
                  </div>
                ) : (
                  <span className="upload-hint">PDF files only • Max 10MB</span>
                )}
              </div>
            </div>
          </div>
        </div>

        <div className="chat-section">
          <form onSubmit={onAsk} className="question-form">
            <div className="input-container">
              <input
                type="text"
                placeholder="Ask a question about your uploaded documents..."
                value={question}
                onChange={e => setQuestion(e.target.value)}
                className="question-input"
                disabled={!sessionId || loading}
                required
                minLength={3}
              />
              <button 
                type="submit"
                disabled={!sessionId || loading || !question.trim()}
                className="ask-button"
              >
                {loading ? (
                  <>
                    <div className="button-spinner"></div>
                    Analyzing...
                  </>
                ) : (
                  <>
                    <span className="button-icon">🤖</span>
                    Ask AI
                  </>
                )}
              </button>
            </div>
          </form>

          <div className="messages-container">
            {messages.length === 0 ? (
              <div className="empty-state">
                <div className="empty-icon">💬</div>
                <h3>No conversations yet</h3>
                <p>Upload a medical document and start asking questions to get AI-powered insights.</p>
              </div>
            ) : (
              <div className="messages-list">
                {messages.map((m, i) => (
                  <div key={i} className={`message message-${m.role}`}>
                    <div className="message-header">
                      <div className="message-avatar">
                        {m.role === 'user' ? '👤' : m.role === 'system' ? '📋' : '🤖'}
                      </div>
                      <div className="message-info">
                        <span className="message-role">
                          {m.role === 'user' ? 'You' : m.role === 'system' ? 'System' : 'AI Assistant'}
                        </span>
                        <span className="message-time">
                          {new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                        </span>
                      </div>
                    </div>
                    <div className="message-content">
                      {m.text}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

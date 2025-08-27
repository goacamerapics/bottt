import React, { useEffect, useRef, useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE || 'https://work-1-xygbavqokluxeivs.prod-runtime.all-hands.dev'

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
    <div style={{ maxWidth: 900, margin: '0 auto', padding: 16, fontFamily: 'system-ui, sans-serif' }}>
      <h1>Healthcare Chatbot</h1>
      <p style={{ color: '#555' }}>For informational purposes only. Not a substitute for professional medical advice.</p>

      <div style={{ display: 'flex', gap: 12, alignItems: 'center', marginBottom: 12 }}>
        <input
          type="number"
          min="0"
          max="120"
          placeholder="Patient age"
          value={age}
          onChange={e => setAge(e.target.value)}
          style={{ width: 140 }}
        />
        <input type="file" accept="application/pdf" onChange={onUpload} ref={fileInput} disabled={!sessionId || uploading} />
        <span style={{ fontSize: 12, color: uploading ? '#a60' : '#555' }}>
          {uploading ? 'Uploading...' : 'Add PDFs to the backend index for this session'}
        </span>
      </div>

      <form onSubmit={onAsk} style={{ display: 'flex', gap: 8, marginBottom: 16 }}>
        <input
          type="text"
          placeholder="Ask a question"
          value={question}
          onChange={e => setQuestion(e.target.value)}
          style={{ flex: 1, padding: 8 }}
          disabled={!sessionId || loading}
          required
          minLength={3}
        />
        <button disabled={!sessionId || loading}>
          {loading ? 'Asking...' : 'Ask'}
        </button>
      </form>

      <div style={{ display: 'flex', flexDirection: 'column-reverse', gap: 8 }}>
        {messages.map((m, i) => (
          <div key={i} style={{ padding: 12, borderRadius: 8, background: m.role === 'user' ? '#e6f7ff' : m.role === 'system' ? '#f0f0f0' : '#fffbe6', whiteSpace: 'pre-wrap' }}>
            <strong>{m.role}:</strong> {m.text}
          </div>
        ))}
      </div>
    </div>
  )
}

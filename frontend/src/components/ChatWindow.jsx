import { useState, useRef, useEffect } from 'react'
import { sendChat } from '../api/client'
import MessageBubble from './MessageBubble'

export default function ChatWindow() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [heavy, setHeavy] = useState(false)
  const [loading, setLoading] = useState(false)
  const endRef = useRef(null)

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  async function handleSend() {
    const text = input.trim()
    if (!text || loading) return
    const next = [...messages, { role: 'user', content: text }]
    setMessages(next)
    setInput('')
    setLoading(true)
    try {
      const reply = await sendChat(next, { heavy })
      setMessages([...next, { role: 'assistant', content: reply }])
    } catch (e) {
      setMessages([
        ...next,
        { role: 'assistant', content: `⚠️ Error: ${e.message}` },
      ])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col h-full max-w-3xl mx-auto w-full">
      <div className="flex-1 overflow-y-auto p-4">
        {messages.map((m, i) => (
          <MessageBubble key={i} role={m.role} content={m.content} />
        ))}
        {loading && (
          <div className="text-slate-500 text-sm italic">Kiban is thinking…</div>
        )}
        <div ref={endRef} />
      </div>

      <div className="border-t border-slate-800 p-3 flex items-center gap-2">
        <label className="flex items-center gap-1 text-xs text-slate-400 select-none">
          <input
            type="checkbox"
            checked={heavy}
            onChange={(e) => setHeavy(e.target.checked)}
          />
          Heavy
        </label>
        <input
          className="flex-1 bg-slate-800 text-slate-100 rounded-lg px-3 py-2 text-sm outline-none focus:ring-1 focus:ring-indigo-500"
          value={input}
          placeholder="Ask Kiban to build something…"
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
        />
        <button
          onClick={handleSend}
          disabled={loading}
          className="bg-indigo-600 hover:bg-indigo-500 disabled:opacity-50 text-white rounded-lg px-4 py-2 text-sm"
        >
          Send
        </button>
      </div>
    </div>
  )
}

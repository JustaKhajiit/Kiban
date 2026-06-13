import ChatWindow from './components/ChatWindow'

export default function App() {
  return (
    <div className="h-screen bg-slate-900 text-slate-100 flex flex-col">
      <header className="border-b border-slate-800 px-4 py-3 flex items-center gap-2">
        <span className="text-xl font-semibold">基盤</span>
        <span className="text-slate-400 text-sm">Kiban — self-expanding AI</span>
      </header>
      <main className="flex-1 overflow-hidden">
        <ChatWindow />
      </main>
    </div>
  )
}
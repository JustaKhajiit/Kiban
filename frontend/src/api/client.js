import axios from 'axios'

const api = axios.create({ baseURL: 'http://localhost:8000' })

export async function sendChat(messages, { heavy = false } = {}) {
  const { data } = await api.post('/api/chat', { messages, heavy })
  return data.reply
}

export async function listTools() {
  const { data } = await api.get('/api/tools')
  return data.tools
}

export default api
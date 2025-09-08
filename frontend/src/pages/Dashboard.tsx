import { useEffect, useState } from 'react'
import { useNavigate, useParams, Link } from 'react-router-dom'
import { api } from '../lib/api'

type Topic = { id: number; title: string; seed_keyword: string; status: string }

export default function Dashboard() {
  const { id } = useParams()
  const projectId = Number(id)
  const [seed, setSeed] = useState('off-plan property Dubai')
  const [topics, setTopics] = useState<Topic[]>([])
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) navigate('/login')
    api.get(`/topics/${projectId}`).then(r => setTopics(r.data))
  }, [projectId])

  async function generateTopics(e: React.FormEvent) {
    e.preventDefault()
    setLoading(true)
    try {
      const res = await api.post('/topics/generate', { project_id: projectId, seed_keyword: seed, max_results: 10 })
      setTopics([...res.data, ...topics])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="grid md:grid-cols-3 gap-6">
      <div className="md:col-span-1 bg-white shadow rounded p-4">
        <h2 className="font-semibold mb-3">Generate Topics</h2>
        <form onSubmit={generateTopics} className="space-y-3">
          <input className="w-full border rounded px-3 py-2" value={seed} onChange={e=>setSeed(e.target.value)} />
          <button className="bg-blue-600 text-white px-4 py-2 rounded w-full disabled:opacity-50" disabled={loading}>
            {loading ? 'Generating…' : 'Generate Topics'}
          </button>
        </form>
        <div className="mt-4 text-sm text-gray-600">
          <Link to={`/project/${projectId}/drafts`} className="text-blue-600">View Drafts</Link>
        </div>
      </div>

      <div className="md:col-span-2 bg-white shadow rounded p-4">
        <h2 className="font-semibold mb-3">Suggested Topics</h2>
        <ul className="space-y-2">
          {topics.map(t => (
            <li key={t.id} className="flex items-center justify-between">
              <div>
                <div className="font-medium">{t.title}</div>
                <div className="text-xs text-gray-500">Seed: {t.seed_keyword}</div>
              </div>
              <Link className="text-sm text-blue-600" to={`/project/${projectId}/drafts?topic=${t.id}`}>Draft</Link>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}



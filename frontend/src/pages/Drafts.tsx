import { useEffect, useMemo, useState } from 'react'
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom'
import { api } from '../lib/api'

type Draft = { id: number; title: string; status: string; drive_web_view_link?: string | null }
type Topic = { id: number; title: string }

export default function Drafts() {
  const { id } = useParams()
  const projectId = Number(id)
  const [drafts, setDrafts] = useState<Draft[]>([])
  const [topics, setTopics] = useState<Topic[]>([])
  const [tone, setTone] = useState('informative')
  const [audience, setAudience] = useState('investors')
  const [wordCount, setWordCount] = useState(1200)
  const [loading, setLoading] = useState(false)
  const [params] = useSearchParams()
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) navigate('/login')
    api.get(`/drafts/${projectId}`).then(r => setDrafts(r.data))
    api.get(`/topics/${projectId}`).then(r => setTopics(r.data))
  }, [projectId])

  const selectedTopicId = useMemo(() => Number(params.get('topic') || 0), [params])

  async function generateDraft(e: React.FormEvent) {
    e.preventDefault()
    if (!selectedTopicId) return
    setLoading(true)
    try {
      const res = await api.post('/drafts/generate', { topic_id: selectedTopicId, tone, audience, word_count: wordCount })
      setDrafts([res.data, ...drafts])
    } catch (e: any) {
      alert(e?.response?.data?.detail || 'Failed to generate')
    } finally {
      setLoading(false)
    }
  }

  async function uploadDraft(draftId: number) {
    const res = await api.post(`/upload/${draftId}`)
    setDrafts(drafts.map(d => d.id === draftId ? res.data : d))
  }

  return (
    <div className="grid md:grid-cols-3 gap-6">
      <div className="bg-white shadow rounded p-4">
        <h2 className="font-semibold mb-3">Draft Article</h2>
        <form onSubmit={generateDraft} className="space-y-3">
          <select className="w-full border rounded px-3 py-2" defaultValue={selectedTopicId}>
            <option value={0}>Select topic…</option>
            {topics.map(t => (<option key={t.id} value={t.id}>{t.title}</option>))}
          </select>
          <input className="w-full border rounded px-3 py-2" placeholder="Tone" value={tone} onChange={e=>setTone(e.target.value)} />
          <input className="w-full border rounded px-3 py-2" placeholder="Audience" value={audience} onChange={e=>setAudience(e.target.value)} />
          <input type="number" className="w-full border rounded px-3 py-2" placeholder="Word count" value={wordCount} onChange={e=>setWordCount(parseInt(e.target.value))} />
          <button className="bg-blue-600 text-white px-4 py-2 rounded w-full disabled:opacity-50" disabled={loading || !selectedTopicId}>
            {loading ? 'Drafting…' : 'Draft Article'}
          </button>
        </form>
        <div className="mt-4 text-sm">
          <Link to={`/project/${projectId}`} className="text-blue-600">Back to Topics</Link>
        </div>
      </div>

      <div className="md:col-span-2 bg-white shadow rounded p-4">
        <h2 className="font-semibold mb-3">Drafts</h2>
        <ul className="space-y-3">
          {drafts.map(d => (
            <li key={d.id} className="border rounded p-3"> 
              <div className="flex items-center justify-between">
                <div>
                  <div className="font-medium">{d.title}</div>
                  <div className="text-xs text-gray-500">Status: {d.status}</div>
                </div>
                <div className="space-x-2 text-sm">
                  <Link className="text-blue-600" to={`/draft/${d.id}`}>Preview</Link>
                  {d.status !== 'uploaded' && (
                    <button onClick={() => uploadDraft(d.id)} className="text-green-700">Upload</button>
                  )}
                  {d.drive_web_view_link && (
                    <a className="text-gray-700" href={d.drive_web_view_link} target="_blank">Drive</a>
                  )}
                </div>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}



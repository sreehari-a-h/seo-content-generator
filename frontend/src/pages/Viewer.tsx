import { useEffect, useState } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { api } from '../lib/api'

type Draft = { id: number; title: string; content_markdown?: string | null }

export default function Viewer() {
  const { id } = useParams()
  const draftId = Number(id)
  const [draft, setDraft] = useState<Draft | null>(null)
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) navigate('/login')
    api.get(`/drafts/item/${draftId}`).then(r => setDraft(r.data))
  }, [draftId])

  return (
    <div className="bg-white shadow rounded p-4">
      <h1 className="text-xl font-semibold mb-4">Draft Preview</h1>
      {!draft ? (
        <div className="text-sm text-gray-600">Open from Drafts list to see content.</div>
      ) : (
        <article>
          <h2 className="text-lg font-medium mb-2">{draft.title}</h2>
          <pre className="whitespace-pre-wrap text-sm">{draft.content_markdown}</pre>
        </article>
      )}
    </div>
  )
}



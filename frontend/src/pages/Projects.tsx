import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { api } from '../lib/api'

type Project = { id: number; name: string; key: string }

export default function Projects() {
  const [projects, setProjects] = useState<Project[]>([])
  const [name, setName] = useState('')
  const [key, setKey] = useState('')
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) navigate('/login')
    api.get('/projects/').then(r => setProjects(r.data))
  }, [])

  async function createProject(e: React.FormEvent) {
    e.preventDefault()
    const res = await api.post('/projects/', { name, key })
    setProjects([res.data, ...projects])
    setName(''); setKey('')
  }

  return (
    <div className="grid md:grid-cols-2 gap-6">
      <div className="bg-white shadow rounded p-4">
        <h2 className="font-semibold mb-3">Projects</h2>
        <ul className="space-y-2">
          {projects.map(p => (
            <li key={p.id} className="flex items-center justify-between">
              <div>
                <div className="font-medium">{p.name}</div>
                <div className="text-xs text-gray-500">{p.key}</div>
              </div>
              <Link className="text-blue-600 text-sm" to={`/project/${p.id}`}>Open</Link>
            </li>
          ))}
        </ul>
      </div>

      <div className="bg-white shadow rounded p-4">
        <h2 className="font-semibold mb-3">Create Project</h2>
        <form onSubmit={createProject} className="space-y-3">
          <input className="w-full border rounded px-3 py-2" placeholder="Name" value={name} onChange={e=>setName(e.target.value)} />
          <input className="w-full border rounded px-3 py-2" placeholder="Key (e.g. offplan-market)" value={key} onChange={e=>setKey(e.target.value)} />
          <button className="bg-green-600 text-white px-4 py-2 rounded">Create</button>
        </form>
      </div>
    </div>
  )
}



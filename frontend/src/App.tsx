import { Routes, Route, Navigate, Link } from 'react-router-dom'
import Login from './pages/Login'
import Projects from './pages/Projects'
import Dashboard from './pages/Dashboard'
import Drafts from './pages/Drafts'
import Viewer from './pages/Viewer'

export default function App() {
  return (
    <div className="min-h-screen">
      <nav className="bg-white border-b border-gray-200">
        <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
          <Link to="/" className="font-semibold">AI SEO Drafts</Link>
          <div className="space-x-4 text-sm">
            <Link to="/projects">Projects</Link>
          </div>
        </div>
      </nav>
      <div className="max-w-6xl mx-auto px-4 py-6">
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/projects" element={<Projects />} />
          <Route path="/project/:id" element={<Dashboard />} />
          <Route path="/project/:id/drafts" element={<Drafts />} />
          <Route path="/draft/:id" element={<Viewer />} />
          <Route path="*" element={<Navigate to="/projects" replace />} />
        </Routes>
      </div>
    </div>
  )
}



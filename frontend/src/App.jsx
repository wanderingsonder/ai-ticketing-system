import React, { useEffect, useState, useCallback } from 'react'
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell,
} from 'recharts'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const SEVERITY_COLOR = {
  Critical: '#d9604f',
  High: '#e8a33d',
  Medium: '#5b8ff0',
  Low: '#4fb8a8',
}

const PIE_COLORS = ['#e8a33d', '#4fb8a8', '#5b8ff0', '#d9604f', '#8a97a3']

function Panel({ title, children, right }) {
  return (
    <div style={{
      background: 'var(--panel)', border: '1px solid var(--line)',
      borderRadius: 10, padding: '16px 18px', marginBottom: 16,
    }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 12 }}>
        <div style={{
          fontFamily: 'var(--font-display)', fontSize: 11, letterSpacing: '0.12em',
          textTransform: 'uppercase', color: 'var(--text-dim)',
        }}>{title}</div>
        {right}
      </div>
      {children}
    </div>
  )
}

function SeverityDot({ severity }) {
  return (
    <span style={{
      display: 'inline-block', width: 8, height: 8, borderRadius: 999,
      background: SEVERITY_COLOR[severity] || '#8a97a3', marginRight: 8,
    }} />
  )
}

export default function App() {
  const [tickets, setTickets] = useState([])
  const [metrics, setMetrics] = useState(null)
  const [selectedId, setSelectedId] = useState(null)
  const [form, setForm] = useState({ subject: '', description: '', customer_name: '', customer_email: '' })
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState(null)

  const refresh = useCallback(async () => {
    try {
      const [tRes, mRes] = await Promise.all([
        fetch(`${API_URL}/tickets`),
        fetch(`${API_URL}/metrics`),
      ])
      if (!tRes.ok || !mRes.ok) throw new Error('Backend unreachable')
      setTickets(await tRes.json())
      setMetrics(await mRes.json())
      setError(null)
    } catch (e) {
      setError('Cannot reach the API at ' + API_URL + '. Is the backend running?')
    }
  }, [])

  useEffect(() => {
    refresh()
    const id = setInterval(refresh, 5000)
    return () => clearInterval(id)
  }, [refresh])

  const selected = tickets.find(t => t.id === selectedId) || tickets[0]

  async function submitTicket(e) {
    e.preventDefault()
    if (!form.subject.trim() || !form.description.trim()) return
    setSubmitting(true)
    try {
      const res = await fetch(`${API_URL}/tickets`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      })
      if (!res.ok) throw new Error('Failed to submit')
      const created = await res.json()
      setForm({ subject: '', description: '', customer_name: '', customer_email: '' })
      await refresh()
      setSelectedId(created.id)
    } catch (e) {
      setError('Could not submit ticket. ' + e.message)
    } finally {
      setSubmitting(false)
    }
  }

  async function resolveTicket(id) {
    await fetch(`${API_URL}/tickets/${id}/resolve`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ resolution_note: 'Marked resolved from dashboard' }),
    })
    refresh()
  }

  const categoryData = metrics
    ? Object.entries(metrics.category_breakdown).map(([name, value]) => ({ name, value }))
    : []
  const severityData = metrics
    ? Object.entries(metrics.severity_breakdown).map(([name, value]) => ({ name, value }))
    : []

  return (
    <div style={{ minHeight: '100vh', padding: '24px 28px' }}>
      <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <div style={{ fontFamily: 'var(--font-display)', fontSize: 20, letterSpacing: '0.02em' }}>
            AI TICKETING &amp; SUPPORT SYSTEM
          </div>
          <div style={{ color: 'var(--text-dim)', fontSize: 13, marginTop: 2 }}>
            Auto-categorization · Solution recommendation · Smart routing · Live metrics
          </div>
        </div>
        <div style={{
          fontFamily: 'var(--font-display)', fontSize: 12, color: error ? 'var(--red)' : 'var(--teal)',
          border: `1px solid ${error ? 'var(--red)' : 'var(--line)'}`, borderRadius: 6, padding: '6px 12px',
        }}>
          {error ? 'API OFFLINE' : 'API CONNECTED'}
        </div>
      </header>

      {error && (
        <div style={{ background: '#3a2020', border: '1px solid var(--red)', color: '#f3c9c3', padding: 12, borderRadius: 8, marginBottom: 16, fontSize: 13 }}>
          {error}
        </div>
      )}

      {/* Metrics row */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 16, marginBottom: 4 }}>
        <Panel title="Total Tickets">
          <div style={{ fontFamily: 'var(--font-display)', fontSize: 32 }}>{metrics?.total_tickets ?? '—'}</div>
          <div style={{ color: 'var(--text-dim)', fontSize: 12 }}>{metrics?.open_tickets ?? 0} open · {metrics?.resolved_tickets ?? 0} resolved</div>
        </Panel>
        <Panel title="Avg Resolution Time">
          <div style={{ fontFamily: 'var(--font-display)', fontSize: 32 }}>
            {metrics?.avg_resolution_minutes != null ? `${metrics.avg_resolution_minutes}m` : '—'}
          </div>
          <div style={{ color: 'var(--text-dim)', fontSize: 12 }}>across resolved tickets</div>
        </Panel>
        <Panel title="Classifier Confidence">
          <div style={{ fontFamily: 'var(--font-display)', fontSize: 32 }}>
            {metrics?.avg_confidence != null ? `${Math.round(metrics.avg_confidence * 100)}%` : '—'}
          </div>
          <div style={{ color: 'var(--text-dim)', fontSize: 12 }}>average top-category score</div>
        </Panel>
        <Panel title="Category Split">
          <div style={{ height: 60 }}>
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={categoryData} dataKey="value" nameKey="name" innerRadius={12} outerRadius={26}>
                  {categoryData.map((_, i) => <Cell key={i} fill={PIE_COLORS[i % PIE_COLORS.length]} />)}
                </Pie>
                <Tooltip contentStyle={{ background: 'var(--panel-2)', border: '1px solid var(--line)', fontSize: 12 }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </Panel>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '360px 1fr 320px', gap: 16 }}>
        {/* Left: intake + queue */}
        <div>
          <Panel title="New Ticket">
            <form onSubmit={submitTicket} style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
              <input placeholder="Subject" value={form.subject}
                onChange={e => setForm(f => ({ ...f, subject: e.target.value }))}
                style={inputStyle} />
              <textarea placeholder="Describe the issue..." value={form.description}
                onChange={e => setForm(f => ({ ...f, description: e.target.value }))}
                rows={4} style={{ ...inputStyle, resize: 'vertical', fontFamily: 'var(--font-body)' }} />
              <input placeholder="Customer name (optional)" value={form.customer_name}
                onChange={e => setForm(f => ({ ...f, customer_name: e.target.value }))}
                style={inputStyle} />
              <button type="submit" disabled={submitting} style={buttonStyle}>
                {submitting ? 'Routing…' : 'Submit & Auto-Route'}
              </button>
            </form>
          </Panel>

          <Panel title={`Queue (${tickets.length})`}>
            <div className="scrollbar" style={{ maxHeight: 420, overflowY: 'auto' }}>
              {tickets.length === 0 && <div style={{ color: 'var(--text-dim)', fontSize: 13 }}>No tickets yet.</div>}
              {tickets.map(t => (
                <div key={t.id} onClick={() => setSelectedId(t.id)}
                  style={{
                    padding: '10px 8px', borderRadius: 6, cursor: 'pointer', marginBottom: 4,
                    background: selected?.id === t.id ? 'var(--panel-2)' : 'transparent',
                    border: '1px solid ' + (selected?.id === t.id ? 'var(--line)' : 'transparent'),
                  }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
                    <span><SeverityDot severity={t.severity} />{t.subject}</span>
                    <span style={{ color: 'var(--text-dim)', fontFamily: 'var(--font-display)' }}>#{t.id}</span>
                  </div>
                  <div style={{ fontSize: 11, color: 'var(--text-dim)', marginTop: 3 }}>
                    {t.category} · {t.assigned_team} · {t.status}
                  </div>
                </div>
              ))}
            </div>
          </Panel>
        </div>

        {/* Middle: selected ticket detail */}
        <div>
          <Panel title="Ticket Detail" right={selected && selected.status === 'Open' && (
            <button onClick={() => resolveTicket(selected.id)} style={{ ...buttonStyle, padding: '4px 12px', fontSize: 12 }}>
              Mark Resolved
            </button>
          )}>
            {!selected ? (
              <div style={{ color: 'var(--text-dim)', fontSize: 13 }}>Select a ticket from the queue.</div>
            ) : (
              <div>
                <div style={{ fontSize: 16, marginBottom: 4 }}>{selected.subject}</div>
                <div style={{ color: 'var(--text-dim)', fontSize: 13, marginBottom: 14 }}>{selected.description}</div>

                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 10, marginBottom: 16 }}>
                  <Stat label="Category" value={selected.category} />
                  <Stat label="Severity" value={selected.severity} color={SEVERITY_COLOR[selected.severity]} />
                  <Stat label="Team" value={selected.assigned_team} />
                  <Stat label="SLA" value={`${selected.sla_hours}h`} />
                </div>

                <SubHeading>Suggested First Response</SubHeading>
                <div style={{ background: 'var(--panel-2)', borderRadius: 8, padding: 12, fontSize: 13, marginBottom: 14 }}>
                  {selected.suggested_response}
                </div>

                <SubHeading>Diagnostic Questions</SubHeading>
                <ul style={{ fontSize: 13, paddingLeft: 18, marginTop: 4, marginBottom: 14 }}>
                  {selected.diagnostic_questions.map((q, i) => <li key={i} style={{ marginBottom: 4 }}>{q}</li>)}
                </ul>

                <SubHeading>Candidate Solutions</SubHeading>
                <ul style={{ fontSize: 13, paddingLeft: 18, marginTop: 4 }}>
                  {selected.solutions.map((s, i) => <li key={i} style={{ marginBottom: 4 }}>{s}</li>)}
                </ul>
              </div>
            )}
          </Panel>
        </div>

        {/* Right: charts */}
        <div>
          <Panel title="Tickets by Category">
            <div style={{ height: 160 }}>
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={categoryData} layout="vertical" margin={{ left: 0 }}>
                  <XAxis type="number" hide />
                  <YAxis type="category" dataKey="name" width={90} tick={{ fill: '#8a97a3', fontSize: 11 }} />
                  <Tooltip contentStyle={{ background: 'var(--panel-2)', border: '1px solid var(--line)', fontSize: 12 }} />
                  <Bar dataKey="value" fill="#e8a33d" radius={[0, 4, 4, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </Panel>
          <Panel title="Tickets by Severity">
            <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
              {severityData.map(s => (
                <div key={s.name} style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
                  <span><SeverityDot severity={s.name} />{s.name}</span>
                  <span style={{ fontFamily: 'var(--font-display)' }}>{s.value}</span>
                </div>
              ))}
              {severityData.length === 0 && <div style={{ color: 'var(--text-dim)', fontSize: 13 }}>No data yet.</div>}
            </div>
          </Panel>
        </div>
      </div>
    </div>
  )
}

function Stat({ label, value, color }) {
  return (
    <div style={{ background: 'var(--panel-2)', borderRadius: 8, padding: '8px 10px' }}>
      <div style={{ fontSize: 10, color: 'var(--text-dim)', textTransform: 'uppercase', letterSpacing: '0.06em' }}>{label}</div>
      <div style={{ fontFamily: 'var(--font-display)', fontSize: 14, color: color || 'var(--text)', marginTop: 2 }}>{value}</div>
    </div>
  )
}

function SubHeading({ children }) {
  return (
    <div style={{ fontSize: 11, letterSpacing: '0.08em', textTransform: 'uppercase', color: 'var(--text-dim)', marginBottom: 2 }}>
      {children}
    </div>
  )
}

const inputStyle = {
  background: 'var(--panel-2)', border: '1px solid var(--line)', borderRadius: 6,
  padding: '8px 10px', color: 'var(--text)', fontSize: 13, outline: 'none',
}

const buttonStyle = {
  background: 'var(--amber)', color: 'var(--ink)', border: 'none', borderRadius: 6,
  padding: '9px 14px', fontWeight: 600, fontSize: 13, cursor: 'pointer',
}

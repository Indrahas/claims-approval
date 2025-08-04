
import React, { useEffect, useState } from 'react'
const api = import.meta.env.VITE_API_BASE

export default function MyReports({ token }) {
  const [rows, setRows] = useState([])

  async function load() {
    const res = await fetch(`${api}/reports/`, { headers:{ 'Authorization':`Bearer ${token}` }})
    const data = await res.json()
    setRows(data.results || [])
  }

  async function submit(id) {
    await fetch(`${api}/reports/${id}/submit/`, { method:'POST', headers:{ 'Authorization':`Bearer ${token}` }})
    load()
  }

  useEffect(()=>{ load() }, [])

  return (
    <div>
      <h3>My Reports</h3>
      <table border="1" cellPadding="6">
        <thead>
          <tr><th>Title</th><th>Total</th><th>State</th><th>Flags</th><th>Action</th></tr>
        </thead>
        <tbody>
          {rows.map(r=>(
            <tr key={r.id}>
              <td>{r.title}</td>
              <td>{r.total} {r.items?.[0]?.currency || 'INR'}</td>
              <td>{r.state}</td>
              <td>{(r.policy_flags||[]).join(', ')}</td>
              <td>{r.state==='DRAFT' ? <button onClick={()=>submit(r.id)}>Submit</button> : '-'}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

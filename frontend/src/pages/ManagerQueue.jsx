
import React, { useEffect, useState } from 'react'
const api = import.meta.env.VITE_API_BASE

export default function ManagerQueue({ token }) {
  const [rows, setRows] = useState([])

  async function load() {
    const res = await fetch(`${api}/manager/queue/`, { headers:{ 'Authorization':`Bearer ${token}` }})
    const data = await res.json()
    setRows(data.results || [])
  }

  async function act(id, type) {
    const path = type==='approve' ? 'approve' : 'reject'
    await fetch(`${api}/manager/${id}/${path}/`, { method:'POST', headers:{ 'Authorization':`Bearer ${token}` }})
    load()
  }

  useEffect(()=>{ load() }, [])

  return (
    <div>
      <h3>Manager Queue</h3>
      <table border="1" cellPadding="6">
        <thead>
          <tr><th>Owner</th><th>Title</th><th>Total</th><th>State</th><th>Flags</th><th>Action</th></tr>
        </thead>
        <tbody>
          {rows.map(r=>(
            <tr key={r.id}>
              <td>{r.owner_email}</td>
              <td>{r.title}</td>
              <td>{r.total}</td>
              <td>{r.state}</td>
              <td>{(r.policy_flags||[]).join(', ')}</td>
              <td>
                {r.state==='SUBMITTED' && (<>
                  <button onClick={()=>act(r.id,'approve')}>Approve</button>{' '}
                  <button onClick={()=>act(r.id,'reject')}>Reject</button>
                </>)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

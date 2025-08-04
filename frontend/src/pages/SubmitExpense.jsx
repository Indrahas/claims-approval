
import React, { useState } from 'react'
const api = import.meta.env.VITE_API_BASE

export default function SubmitExpense({ token }) {
  const [title, setTitle] = useState('Taxi to client site')
  const [items, setItems] = useState([
    { category: 'TRAVEL', amount: 450, currency: 'INR', description:'Airport taxi', receipt_url:'' }
  ])
  const [msg, setMsg] = useState(null)

  function updateItem(i, key, val) {
    setItems(items.map((it, idx)=> idx===i? {...it, [key]:val}: it))
  }

  function addItem() { setItems([...items, { category:'MEALS', amount:300, currency:'INR', description:'', receipt_url:'' }]) }

  async function create() {
    const res = await fetch(`${api}/reports/create/`, {
      method:'POST',
      headers:{ 'Content-Type':'application/json', 'Authorization':`Bearer ${token}` },
      body: JSON.stringify({ title, items })
    })
    const data = await res.json()
    if (!res.ok) return setMsg(JSON.stringify(data))
    setMsg('Created report ' + data.id + ' with flags: ' + data.policy_flags.join(', '))
  }

  return (
    <div>
      <h3>Submit Expense</h3>
      <input value={title} onChange={e=>setTitle(e.target.value)} style={{width:'100%', marginBottom:8}}/>
      {items.map((it,i)=>(
        <div key={i} style={{display:'grid', gridTemplateColumns:'1fr 1fr 1fr 2fr 2fr', gap:8, marginBottom:6}}>
          <input value={it.category} onChange={e=>updateItem(i,'category',e.target.value)} placeholder="category"/>
          <input value={it.amount} onChange={e=>updateItem(i,'amount',e.target.value)} placeholder="amount"/>
          <input value={it.currency} onChange={e=>updateItem(i,'currency',e.target.value)}/>
          <input value={it.description} onChange={e=>updateItem(i,'description',e.target.value)} placeholder="description"/>
          <input value={it.receipt_url} onChange={e=>updateItem(i,'receipt_url',e.target.value)} placeholder="receipt URL"/>
        </div>
      ))}
      <button onClick={addItem}>+ Add Item</button>{' '}
      <button onClick={create}>Create Report</button>
      {msg && <div style={{marginTop:10}}>{msg}</div>}
    </div>
  )
}

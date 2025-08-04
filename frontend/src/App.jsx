
import React, { useState } from 'react'
import Login from './pages/Login'
import SubmitExpense from './pages/SubmitExpense'
import MyReports from './pages/MyReports'
import ManagerQueue from './pages/ManagerQueue'

export default function App() {
  const [token, setToken] = useState(null)
  const [user, setUser] = useState(null)
  const [tab, setTab] = useState('submit')

  if (!token) return <Login onAuth={(t,u)=>{setToken(t); setUser(u)}} />

  return (
    <div style={{fontFamily:'sans-serif', padding:20}}>
      <h2>Expense Approvals</h2>
      <div style={{marginBottom:10}}>
        <button onClick={()=>setTab('submit')}>Submit Expense</button>
        <button onClick={()=>setTab('mine')}>My Reports</button>
        {(user?.role === 'MANAGER') && <button onClick={()=>setTab('manager')}>Manager Queue</button>}
      </div>
      {tab==='submit' && <SubmitExpense token={token} />}
      {tab==='mine' && <MyReports token={token} />}
      {tab==='manager' && <ManagerQueue token={token} />}
    </div>
  )
}

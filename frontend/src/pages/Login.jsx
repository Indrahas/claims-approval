
import React, { useState } from 'react'

export default function Login({ onAuth }) {
  const [email, setEmail] = useState('emp@example.com')
  const [password, setPassword] = useState('password123')
  const [error, setError] = useState(null)

  const api = import.meta.env.VITE_API_BASE

  async function submit(e) {
    e.preventDefault()
    setError(null)
    try {
      const res = await fetch(`${api}/auth/login/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
      })
      if (!res.ok) throw new Error('Login failed')
      const data = await res.json()
      onAuth(data.token, data.user)
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div style={{maxWidth:360, margin:'40px auto'}}>
      <h3>Login</h3>
      <form onSubmit={submit}>
        <input value={email} onChange={e=>setEmail(e.target.value)} placeholder="email" style={{width:'100%', marginBottom:8}}/>
        <input type="password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="password" style={{width:'100%', marginBottom:8}}/>
        <button type="submit">Sign in</button>
      </form>
      {error && <div style={{color:'red'}}>{error}</div>}
      <p>Try manager: mgr@example.com / password123</p>
    </div>
  )
}

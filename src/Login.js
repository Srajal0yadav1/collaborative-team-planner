import React, { useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleLogin = async (e) => {
    e.preventDefault();
    setError("");

    try {
      const params = new URLSearchParams();
      params.append('username', username);
      params.append('password', password);

      const response = await axios.post('http://127.0.0.1:8000/login', params, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
      });

      // --- FIX: Use sessionStorage instead of localStorage ---
      sessionStorage.setItem('access_token', response.data.access_token);
      sessionStorage.setItem('user_role', response.data.role);
      sessionStorage.setItem('username', response.data.username);

      alert("Login Successful!");
      navigate('/calendar');

    } catch (err) {
      console.error("Login failed:", err);
      setError("Invalid Username or Password");
    }
  };

  return (
    <div style={{ display: 'flex', justifyContent: 'center', marginTop: '100px' }}>
      <div style={{ padding: '30px', border: '1px solid #ccc', borderRadius: '8px', boxShadow: '0 4px 8px rgba(0,0,0,0.1)' }}>
        <h2 style={{ textAlign: 'center' }}>Login to Planner</h2>
        
        {error && <p style={{ color: 'red', textAlign: 'center' }}>{error}</p>}

        <form onSubmit={handleLogin} style={{ display: 'flex', flexDirection: 'column', width: '300px' }}>
          <input 
            type="text" placeholder="Username" 
            value={username} onChange={(e) => setUsername(e.target.value)}
            required style={{ marginBottom: '15px', padding: '10px', fontSize: '16px' }}
          />
          <input 
            type="password" placeholder="Password" 
            value={password} onChange={(e) => setPassword(e.target.value)}
            required style={{ marginBottom: '20px', padding: '10px', fontSize: '16px' }}
          />
          <button type="submit" style={{ padding: '10px 20px', backgroundColor: 'blue', color: 'white', border: 'none', cursor: 'pointer', fontSize: '16px' }}>
            Login
          </button>
        </form>

        <p style={{ textAlign: 'center', marginTop: '20px' }}>
          New User? <span onClick={() => navigate('/register')} style={{ color: 'blue', cursor: 'pointer', textDecoration: 'underline' }}>Create Account</span>
        </p>

      </div>
    </div>
  );
}

export default Login;
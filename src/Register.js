import React, { useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

function Register() {
  const [formData, setFormData] = useState({
    username: "",
    password: "",
    // Default to the first valid role
    role: "SDE" 
  });
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleRegister = async (e) => {
    e.preventDefault();
    try {
      // Send data to the backend
      await axios.post('http://127.0.0.1:8000/register', {
        username: formData.username,
        password: formData.password,
        role: formData.role
      });
      
      alert("Registration Successful! Please Login.");
      navigate('/'); // Send them back to Login Page

    } catch (err) {
      console.error(err);
      setError("Registration failed. Username might be taken.");
    }
  };

  return (
    <div style={{ display: 'flex', justifyContent: 'center', marginTop: '50px' }}>
      <div style={{ width: '350px', padding: '20px', border: '1px solid #ccc', borderRadius: '8px', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' }}>
        <h2 style={{ textAlign: 'center' }}>Create Account</h2>
        
        {error && <p style={{ color: 'red', fontSize: '14px' }}>{error}</p>}

        <form onSubmit={handleRegister}>
          <div style={{ marginBottom: '15px' }}>
            <label>Username:</label>
            <input 
              type="text" 
              value={formData.username}
              onChange={(e) => setFormData({...formData, username: e.target.value})}
              required
              style={{ width: '100%', padding: '8px', marginTop: '5px' }}
            />
          </div>

          <div style={{ marginBottom: '15px' }}>
            <label>Password:</label>
            <input 
              type="password" 
              value={formData.password}
              onChange={(e) => setFormData({...formData, password: e.target.value})}
              required
              style={{ width: '100%', padding: '8px', marginTop: '5px' }}
            />
          </div>

          <div style={{ marginBottom: '20px' }}>
            <label>Job Role:</label>
            <select 
              value={formData.role} 
              onChange={(e) => setFormData({...formData, role: e.target.value})}
              style={{ width: '100%', padding: '8px', marginTop: '5px' }}
            >
              <option value="Software Developer">Software Development Engineer (SDE)</option>
              <option value="Tester">Software Tester (QA)</option>
              <option value="Business Analyst">Business Analyst (BA)</option>
              <option value="Admin">Administrator</option>
            </select>
          </div>

          <button type="submit" style={{ width: '100%', padding: '10px', background: 'blue', color: 'white', border: 'none', cursor: 'pointer', borderRadius: '4px' }}>
            Register
          </button>
        </form>
        
        <p style={{ textAlign: 'center', marginTop: '15px', fontSize: '14px' }}>
          Already have an account? <span onClick={() => navigate('/')} style={{ color: 'blue', cursor: 'pointer', textDecoration: 'underline' }}>Login here</span>
        </p>
      </div>
    </div>
  );
}

export default Register;
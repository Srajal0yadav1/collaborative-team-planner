import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Login from './Login';
import CalendarPage from './CalendarPage'; // <--- Import the new file
import Register from './Register';

// Placeholder for Calendar (we will build the real one next)


function App() {
  return (
    <Router>
      <Routes>
        {/* Default Route: Login Page */}
        <Route path="/" element={<Login />} />
        <Route path="/register" element={<Register />} /> {/* <--- Add Route */}
        
        {/* Calendar Route */}
        <Route path="/calendar" element={<CalendarPage/>} />
        
        {/* Redirect unknown pages to Login */}
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </Router>
  );
}

export default App;
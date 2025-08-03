import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import PetRegistry from './components/PetRegistry';
import OwnerPortal from './components/OwnerPortal';
import Navigation from './components/Navigation';
import './App.css';

function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Simulate authentication - in production, check for valid JWT
    const token = localStorage.getItem('auth_token') || 'demo-token';
    if (token) {
      setUser({
        id: 'demo-vet-1',
        name: 'Dr. Maria Rodriguez',
        clinic_id: 'clinic-1',
        token: token
      });
    }
    setLoading(false);
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading PetCare Hub...</p>
        </div>
      </div>
    );
  }

  if (!user) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="bg-white p-8 rounded-lg shadow-lg max-w-md w-full">
          <div className="text-center mb-8">
            <h1 className="text-3xl font-bold text-gray-900 mb-2">🐾 PetCare Hub</h1>
            <p className="text-gray-600">Global Veterinary Management Platform</p>
          </div>
          <button
            onClick={() => {
              localStorage.setItem('auth_token', 'demo-token');
              window.location.reload();
            }}
            className="w-full bg-indigo-600 text-white py-3 px-4 rounded-lg hover:bg-indigo-700 transition-colors"
          >
            Demo Login as Dr. Rodriguez
          </button>
        </div>
      </div>
    );
  }

  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Navigation user={user} />
        <main className="pt-16">
          <Routes>
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
            <Route path="/dashboard" element={<Dashboard user={user} />} />
            <Route path="/pets" element={<PetRegistry user={user} />} />
            <Route path="/owners" element={<OwnerPortal user={user} />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
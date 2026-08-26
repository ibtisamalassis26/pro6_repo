import React, { useState } from 'react';
import { submitLogEvent } from '../services/threatApi';

export default function DetectionForm({ onDetectionComplete }) {
  const [formData, setFormData] = useState({
    source_ip: '192.168.1.100',
    destination_ip: '10.0.0.5',
    event_type: 'login',
    action: 'deny',
    port: 22,
    status: 'failed',
    failed_login_count: 12,
    request_rate_per_min: 150,
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    const result = await submitLogEvent(formData);
    if (onDetectionComplete) onDetectionComplete(result);
  };

  return (
    <form onSubmit={handleSubmit} style={{ border: '1px solid #ccc', padding: '1rem', borderRadius: '8px' }}>
      <h3>Simulate Network Event</h3>
      <div>
        <label>Source IP: </label>
        <input value={formData.source_ip} onChange={(e) => setFormData({ ...formData, source_ip: e.target.value })} />
      </div>
      <div>
        <label>Failed Logins: </label>
        <input type="number" value={formData.failed_login_count} onChange={(e) => setFormData({ ...formData, failed_login_count: parseInt(e.target.value) })} />
      </div>
      <div>
        <label>Req/Min: </label>
        <input type="number" value={formData.request_rate_per_min} onChange={(e) => setFormData({ ...formData, request_rate_per_min: parseFloat(e.target.value) })} />
      </div>
      <button type="submit" style={{ marginTop: '0.5rem' }}>Send Payload</button>
    </form>
  );
}
import React from 'react';

export default function ThreatStats({ stats }) {
  if (!stats) return null;

  return (
    <div style={{ display: 'flex', gap: '1rem', marginBottom: '1.5rem' }}>
      <div style={cardStyle}><strong>Total:</strong> {stats.total_threats}</div>
      <div style={cardStyle}><strong>Low:</strong> {stats.low_risk_count}</div>
      <div style={cardStyle}><strong>Medium:</strong> {stats.medium_risk_count}</div>
      <div style={cardStyle}><strong>High:</strong> {stats.high_risk_count}</div>
      <div style={cardStyle}><strong>Critical:</strong> {stats.critical_risk_count}</div>
    </div>
  );
}

const cardStyle = {
  border: '1px solid #ccc',
  padding: '1rem',
  borderRadius: '8px',
  flex: 1,
  textAlign: 'center',
};
import React from 'react';

export default function RiskBadge({ riskLevel }) {
  const colors = {
    Low: '#22c55e',
    Medium: '#eab308',
    High: '#f97316',
    Critical: '#ef4444',
  };

  const badgeStyle = {
    backgroundColor: colors[riskLevel] || '#6b7280',
    color: '#fff',
    padding: '4px 8px',
    borderRadius: '4px',
    fontWeight: 'bold',
    fontSize: '0.85rem',
  };

  return <span style={badgeStyle}>{riskLevel}</span>;
}
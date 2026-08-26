import React, { useEffect, useState } from 'react';
import ThreatStats from '../components/ThreatStats';
import DetectionForm from '../components/DetectionForm';
import RiskBadge from '../components/RiskBadge';
import { fetchThreats, fetchThreatStats, connectThreatWebSocket } from '../services/threatApi';

export default function Dashboard() {
  const [threats, setThreats] = useState([]);
  const [stats, setStats] = useState(null);
  const [latestReport, setLatestReport] = useState('');

  const loadData = async () => {
    const data = await fetchThreats();
    const statData = await fetchThreatStats();
    setThreats(data);
    setStats(statData);
  };

  useEffect(() => {
    loadData();
    const ws = connectThreatWebSocket((newThreat) => {
      setThreats((prev) => [newThreat, ...prev]);
      if (newThreat.agent_report) {
        setLatestReport(newThreat.agent_report);
      }
      fetchThreatStats().then(setStats);
    });

    return () => ws.close();
  }, []);

  return (
    <div style={{ padding: '2rem', fontFamily: 'sans-serif' }}>
      <h1>Threat Intelligence Dashboard</h1>
      <ThreatStats stats={stats} />
      
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 2fr', gap: '2rem' }}>
        <div>
          <DetectionForm onDetectionComplete={loadData} />
          {latestReport && (
            <div style={{ marginTop: '1rem', padding: '1rem', background: '#f3f4f6', borderRadius: '8px' }}>
              <h4>CrewAI Incident Report</h4>
              <p style={{ whiteSpace: 'pre-wrap' }}>{latestReport}</p>
            </div>
          )}
        </div>

        <div>
          <h3>Live Threat Feed</h3>
          <table border="1" cellPadding="8" style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead>
              <tr>
                <th>Time</th>
                <th>Source IP</th>
                <th>Classification</th>
                <th>Score</th>
                <th>Risk Level</th>
              </tr>
            </thead>
            <tbody>
              {threats.map((t, idx) => (
                <tr key={idx}>
                  <td>{new Date(t.timestamp).toLocaleTimeString()}</td>
                  <td>{t.source_ip}</td>
                  <td>{t.classification}</td>
                  <td>{t.anomaly_score}</td>
                  <td><RiskBadge riskLevel={t.risk_level} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
const API_BASE_URL = 'https://pro6-repo.onrender.com';
const WS_BASE_URL = 'ws://localhost:8000/ws/threats';

export async function fetchThreats() {
  const response = await fetch(`${API_BASE_URL}/threats`);
  return response.json();
}

export async function fetchThreatStats() {
  const response = await fetch(`${API_BASE_URL}/threats/stats`);
  return response.json();
}

export async function submitLogEvent(logEvent) {
  const response = await fetch(`${API_BASE_URL}/detect`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(logEvent),
  });
  return response.json();
}

export function connectThreatWebSocket(onMessageReceived) {
  const ws = new WebSocket(WS_BASE_URL);
  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    onMessageReceived(data);
  };
  return ws;
}
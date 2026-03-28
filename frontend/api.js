const API_BASE = '/api';

export async function getRules() {
  const res = await fetch(`${API_BASE}/compliance/rules`);
  return res.json();
}

export async function getTripCompliance(tripId) {
  const res = await fetch(`${API_BASE}/compliance/trip/${tripId}`);
  return res.json();
}

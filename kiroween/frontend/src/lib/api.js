const API_BASE = 'http://localhost:5000';

export const api = {
  async startGame(theme = 'haunted_manor') {
    const response = await fetch(`${API_BASE}/start`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ theme })
    });
    return response.json();
  },

  async performAction(sessionId, action) {
    const response = await fetch(`${API_BASE}/action`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, action })
    });
    return response.json();
  },

  async getMap(sessionId) {
    const response = await fetch(`${API_BASE}/map/${sessionId}`);
    return response.json();
  },

  async getSession(sessionId) {
    const response = await fetch(`${API_BASE}/session/${sessionId}`);
    return response.json();
  },

  async getKiroFiles() {
    const response = await fetch(`${API_BASE}/kiro-files`);
    return response.json();
  },

  async getKiroFile(filename) {
    const response = await fetch(`${API_BASE}/kiro-files/${filename}`);
    return response.json();
  },

  async getThemes() {
    const response = await fetch(`${API_BASE}/themes`);
    return response.json();
  }
};

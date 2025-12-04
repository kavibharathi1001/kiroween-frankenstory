import React, { useState, useEffect } from 'react';
import { api } from './lib/api';
import SceneCard from './components/SceneCard';
import KiroPane from './components/KiroPane';
import MapPanel from './components/MapPanel';
import ScorePanel from './components/ScorePanel';
import GlitchOverlay from './components/GlitchOverlay';
import './styles/app.css';
import './styles/glitch.css';

function App() {
  const [gameState, setGameState] = useState(null);
  const [sessionId, setSessionId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [glitchActive, setGlitchActive] = useState(false);
  const [history, setHistory] = useState([]);
  const [themes, setThemes] = useState([]);
  const [selectedTheme, setSelectedTheme] = useState('haunted_manor');

  useEffect(() => {
    loadThemes();
  }, []);

  const loadThemes = async () => {
    try {
      const data = await api.getThemes();
      setThemes(data.themes);
    } catch (error) {
      console.error('Failed to load themes:', error);
    }
  };

  const startGame = async () => {
    setLoading(true);
    try {
      const data = await api.startGame(selectedTheme);
      setSessionId(data.session_id);
      setGameState(data);
      setHistory([{ action: 'START', text: data.scene.description }]);
    } catch (error) {
      console.error('Failed to start game:', error);
    }
    setLoading(false);
  };

  const performAction = async (action) => {
    if (!sessionId || loading) return;
    
    setLoading(true);
    try {
      const data = await api.performAction(sessionId, action);
      setGameState(data);
      
      setHistory(prev => [
        ...prev,
        { action: action.toUpperCase(), text: data.scene.description }
      ]);

      if (data.glitch_status && data.glitch_status.triggered) {
        setGlitchActive(true);
        setTimeout(() => setGlitchActive(false), 3000);
      }
    } catch (error) {
      console.error('Failed to perform action:', error);
    }
    setLoading(false);
  };

  if (!gameState) {
    return (
      <div className="start-screen">
        <div className="title-container">
          <h1 className="glitch-text" data-text="FRANKENSTORY">FRANKENSTORY</h1>
          <p className="subtitle">The Living AI Horror Engine</p>
        </div>
        
        <div className="theme-selector">
          <h2>SELECT YOUR NIGHTMARE</h2>
          <div className="theme-buttons">
            {themes.map(theme => (
              <button
                key={theme}
                className={`theme-btn ${selectedTheme === theme ? 'selected' : ''}`}
                onClick={() => setSelectedTheme(theme)}
              >
                {theme.replace(/_/g, ' ').toUpperCase()}
              </button>
            ))}
          </div>
        </div>

        <button className="start-btn" onClick={startGame} disabled={loading}>
          {loading ? 'INITIALIZING...' : 'BEGIN'}
        </button>

        <div className="warning">
          ⚠️ WARNING: This experience may generate corrupted files in your system ⚠️
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      {glitchActive && <GlitchOverlay />}
      
      <div className="main-container">
        <div className="left-panel">
          <ScorePanel score={gameState.score} />
          <MapPanel map={gameState.map} position={gameState.position} />
        </div>

        <div className="center-panel">
          <SceneCard 
            scene={gameState.scene}
            onAction={performAction}
            loading={loading}
            glitchStatus={gameState.glitch_status}
          />
          
          <div className="history-panel">
            <h3>HISTORY</h3>
            <div className="history-list">
              {history.slice(-5).reverse().map((entry, idx) => (
                <div key={idx} className="history-entry">
                  <span className="history-action">[{entry.action}]</span>
                  <span className="history-text">{entry.text.substring(0, 100)}...</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="right-panel">
          <KiroPane sessionId={sessionId} />
        </div>
      </div>
    </div>
  );
}

export default App;

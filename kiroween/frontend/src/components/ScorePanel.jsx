import React from 'react';

function ScorePanel({ score }) {
  if (!score) return null;

  const getBarColor = (key, value) => {
    if (key === 'sanity') return value < 30 ? '#f00' : value < 60 ? '#ff0' : '#0f0';
    if (key === 'fear' || key === 'danger') return value > 70 ? '#f00' : value > 40 ? '#ff0' : '#0f0';
    return '#0f0';
  };

  return (
    <div className="score-panel">
      <h3>STATUS</h3>
      {Object.entries(score).map(([key, value]) => (
        <div key={key} className="score-item">
          <div className="score-label">{key.toUpperCase()}</div>
          <div className="score-bar-container">
            <div 
              className="score-bar"
              style={{ 
                width: `${value}%`,
                backgroundColor: getBarColor(key, value)
              }}
            />
          </div>
          <div className="score-value">{value}</div>
        </div>
      ))}
    </div>
  );
}

export default ScorePanel;

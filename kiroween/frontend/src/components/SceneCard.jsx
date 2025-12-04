import React from 'react';

function SceneCard({ scene, onAction, loading, glitchStatus }) {
  const actions = scene.choices || ['look', 'run', 'hide', 'inspect', 'open'];

  return (
    <div className="scene-card">
      <div className="scene-header">
        <span className="room-type">{scene.room_type?.toUpperCase() || 'UNKNOWN'}</span>
      </div>

      <div className="scene-description">
        <p>{scene.description}</p>
      </div>

      {glitchStatus && glitchStatus.triggered && (
        <div className="glitch-alert">
          <div className="glitch-message">{glitchStatus.message}</div>
          <div className="glitch-effect">{glitchStatus.effect}</div>
          <div className="glitch-file">
            📁 Generated: <code>{glitchStatus.generated_file}</code>
          </div>
        </div>
      )}

      <div className="action-buttons">
        {actions.map(action => (
          <button
            key={action}
            className="action-btn"
            onClick={() => onAction(action)}
            disabled={loading}
          >
            {action.toUpperCase()}
          </button>
        ))}
      </div>

      {loading && (
        <div className="loading-indicator">
          <span className="loading-text">PROCESSING...</span>
        </div>
      )}
    </div>
  );
}

export default SceneCard;

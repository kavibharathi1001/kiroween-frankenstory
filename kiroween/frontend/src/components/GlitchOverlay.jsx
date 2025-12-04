import React from 'react';

function GlitchOverlay() {
  return (
    <div className="glitch-overlay">
      <div className="glitch-screen">
        <div className="glitch-line" style={{ top: '20%' }}></div>
        <div className="glitch-line" style={{ top: '45%' }}></div>
        <div className="glitch-line" style={{ top: '70%' }}></div>
        <div className="glitch-text-overlay">
          ⚠️ REALITY FRACTURE DETECTED ⚠️
        </div>
      </div>
    </div>
  );
}

export default GlitchOverlay;

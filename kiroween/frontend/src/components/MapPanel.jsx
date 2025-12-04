import React from 'react';

function MapPanel({ map, position }) {
  if (!map || !position) return null;

  const [currentX, currentY] = position;

  return (
    <div className="map-panel">
      <h3>MAP</h3>
      <div className="map-grid">
        {map.map((row, y) => (
          <div key={y} className="map-row">
            {row.map((cell, x) => {
              const isCurrent = x === currentX && y === currentY;
              const isExplored = cell.explored;
              
              let cellClass = 'map-cell';
              if (isCurrent) cellClass += ' current';
              if (isExplored) cellClass += ' explored';
              
              return (
                <div key={x} className={cellClass} title={cell.type}>
                  {isCurrent ? '👁️' : isExplored ? '•' : '?'}
                </div>
              );
            })}
          </div>
        ))}
      </div>
      <div className="map-legend">
        <span>👁️ You</span>
        <span>• Explored</span>
        <span>? Unknown</span>
      </div>
    </div>
  );
}

export default MapPanel;

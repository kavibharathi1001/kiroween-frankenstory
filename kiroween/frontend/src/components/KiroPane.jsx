import React, { useState, useEffect } from 'react';
import { api } from '../lib/api';

function KiroPane({ sessionId }) {
  const [files, setFiles] = useState([]);
  const [selectedFile, setSelectedFile] = useState(null);
  const [fileContent, setFileContent] = useState('');

  useEffect(() => {
    if (sessionId) {
      loadFiles();
      const interval = setInterval(loadFiles, 5000);
      return () => clearInterval(interval);
    }
  }, [sessionId]);

  const loadFiles = async () => {
    try {
      const data = await api.getKiroFiles();
      setFiles(data.files);
    } catch (error) {
      console.error('Failed to load Kiro files:', error);
    }
  };

  const loadFileContent = async (filename) => {
    try {
      const data = await api.getKiroFile(filename);
      setFileContent(data.content);
      setSelectedFile(filename);
    } catch (error) {
      console.error('Failed to load file content:', error);
    }
  };

  return (
    <div className="kiro-pane">
      <div className="kiro-header">
        <h3>🔥 KIRO GENERATED FILES</h3>
        <span className="file-count">{files.length} corrupted modules</span>
      </div>

      <div className="file-list">
        {files.length === 0 ? (
          <div className="no-files">No glitches detected yet...</div>
        ) : (
          files.map(file => (
            <div
              key={file}
              className={`file-item ${selectedFile === file ? 'selected' : ''}`}
              onClick={() => loadFileContent(file)}
            >
              📄 {file}
            </div>
          ))
        )}
      </div>

      {selectedFile && (
        <div className="file-viewer">
          <div className="file-viewer-header">
            <span>{selectedFile}</span>
            <button onClick={() => setSelectedFile(null)}>✕</button>
          </div>
          <pre className="file-content">{fileContent}</pre>
        </div>
      )}
    </div>
  );
}

export default KiroPane;

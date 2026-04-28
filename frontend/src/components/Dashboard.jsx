import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getFaculties, getLevels, getChapters } from '../api';

export default function Dashboard() {
  const [faculties, setFaculties] = useState([]);
  const [levels, setLevels] = useState([]);
  const [chapters, setChapters] = useState([]);

  const [selectedFaculty, setSelectedFaculty] = useState('');
  const [selectedLevel, setSelectedLevel] = useState('');
  const [selectedChapter, setSelectedChapter] = useState('');
  const [isCombinedMode, setIsCombinedMode] = useState(false);

  const navigate = useNavigate();

  useEffect(() => {
    getFaculties().then(res => setFaculties(res.data)).catch(console.error);
  }, []);

  useEffect(() => {
    if (selectedFaculty) {
      getLevels(selectedFaculty).then(res => setLevels(res.data)).catch(console.error);
      setSelectedLevel('');
      setSelectedChapter('');
    }
  }, [selectedFaculty]);

  useEffect(() => {
    if (selectedLevel && !isCombinedMode) {
      getChapters(selectedLevel).then(res => setChapters(res.data)).catch(console.error);
      setSelectedChapter('');
    }
  }, [selectedLevel, isCombinedMode]);

  const handleStart = () => {
    if (isCombinedMode) {
      navigate(`/practice?level_id=${selectedLevel}&mode=combined`);
    } else {
      navigate(`/practice?chapter_id=${selectedChapter}&level_id=${selectedLevel}&mode=chapter`);
    }
  };

  const canStart = isCombinedMode ? selectedLevel !== '' : selectedChapter !== '';

  return (
    <div className="card animate-fade-in">
      <h2>Select Practice Mode</h2>
      <p className="text-secondary" style={{ marginBottom: '1.5rem', color: 'var(--text-secondary)' }}>Choose your faculty and level to get started.</p>
      
      <div className="dashboard-form">
        <div className="form-group">
          <label>Faculty</label>
          <select value={selectedFaculty} onChange={(e) => setSelectedFaculty(e.target.value)}>
            <option value="">-- Select Faculty --</option>
            {faculties.map(f => <option key={f.id} value={f.id}>{f.name}</option>)}
          </select>
        </div>

        {selectedFaculty && (
          <div className="form-group animate-fade-in">
            <label>Level</label>
            <select value={selectedLevel} onChange={(e) => setSelectedLevel(e.target.value)}>
              <option value="">-- Select Level --</option>
              {levels.map(l => <option key={l.id} value={l.id}>{l.name}</option>)}
            </select>
          </div>
        )}

        {selectedLevel && (
          <div className="form-group animate-fade-in">
            <label>Practice Mode</label>
            <div className="toggle-group">
              <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', cursor: 'pointer', fontWeight: 'normal' }}>
                <input 
                  type="radio" 
                  name="mode" 
                  checked={!isCombinedMode} 
                  onChange={() => setIsCombinedMode(false)} 
                  style={{ accentColor: 'var(--primary-color)' }}
                />
                Chapter-wise Practice
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', cursor: 'pointer', fontWeight: 'normal', marginLeft: '1rem' }}>
                <input 
                  type="radio" 
                  name="mode" 
                  checked={isCombinedMode} 
                  onChange={() => setIsCombinedMode(true)} 
                  style={{ accentColor: 'var(--primary-color)' }}
                />
                Combined (All Chapters)
              </label>
            </div>
          </div>
        )}

        {selectedLevel && !isCombinedMode && (
          <div className="form-group animate-fade-in">
            <label>Chapter</label>
            <select value={selectedChapter} onChange={(e) => setSelectedChapter(e.target.value)}>
              <option value="">-- Select Chapter --</option>
              {chapters.map(c => <option key={c.id} value={c.id}>{c.name}</option>)}
            </select>
          </div>
        )}

        <button 
          className="btn-primary" 
          disabled={!canStart} 
          onClick={handleStart}
          style={{ marginTop: '1rem', padding: '0.75rem', fontSize: '1.1rem' }}
        >
          Start Practice
        </button>
      </div>
    </div>
  );
}

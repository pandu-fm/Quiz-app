import React, { useState, useEffect } from 'react';
import { 
  getFaculties, getLevels, getChapters, getQuestions,
  createFaculty, deleteFaculty, 
  createLevel, deleteLevel,
  createChapter, deleteChapter,
  createQuestion, deleteQuestion
} from '../api';
import { Trash2 } from 'lucide-react';

const AdminFaculties = () => {
  const [faculties, setFaculties] = useState([]);
  const [name, setName] = useState('');

  const fetchFaculties = () => getFaculties().then(res => setFaculties(res.data));
  useEffect(() => { fetchFaculties(); }, []);

  const handleAdd = (e) => {
    e.preventDefault();
    createFaculty({ name }).then(() => {
      setName('');
      fetchFaculties();
    });
  };

  return (
    <div>
      <h3>Manage Faculties</h3>
      <form onSubmit={handleAdd} style={{ display: 'flex', gap: '0.5rem', marginBottom: '1.5rem' }}>
        <input style={{ padding: '0.5rem', flex: 1, borderRadius: '6px' }} placeholder="Faculty Name" value={name} onChange={e => setName(e.target.value)} required />
        <button className="btn-primary" type="submit">Add Faculty</button>
      </form>
      <ul style={{ listStyle: 'none', padding: 0 }}>
        {faculties.map(f => (
          <li key={f.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '0.5rem', borderBottom: '1px solid var(--border-color)' }}>
            <span>{f.name}</span>
            <button onClick={() => deleteFaculty(f.id).then(fetchFaculties)} style={{ color: 'var(--danger-color)', background: 'none' }}><Trash2 size={16}/></button>
          </li>
        ))}
      </ul>
    </div>
  );
};

const AdminLevels = () => {
  const [faculties, setFaculties] = useState([]);
  const [selectedFaculty, setSelectedFaculty] = useState('');
  const [levels, setLevels] = useState([]);
  const [name, setName] = useState('');

  useEffect(() => { getFaculties().then(res => setFaculties(res.data)); }, []);
  
  const fetchLevels = () => {
    if (selectedFaculty) getLevels(selectedFaculty).then(res => setLevels(res.data));
  };
  useEffect(() => { fetchLevels(); }, [selectedFaculty]);

  const handleAdd = (e) => {
    e.preventDefault();
    createLevel({ name, faculty: selectedFaculty }).then(() => {
      setName('');
      fetchLevels();
    });
  };

  return (
    <div>
      <h3>Manage Levels</h3>
      <div className="form-group" style={{ marginBottom: '1rem' }}>
        <select value={selectedFaculty} onChange={e => setSelectedFaculty(e.target.value)}>
          <option value="">-- Select Faculty --</option>
          {faculties.map(f => <option key={f.id} value={f.id}>{f.name}</option>)}
        </select>
      </div>

      {selectedFaculty && (
        <>
          <form onSubmit={handleAdd} style={{ display: 'flex', gap: '0.5rem', marginBottom: '1.5rem' }}>
            <input style={{ padding: '0.5rem', flex: 1, borderRadius: '6px' }} placeholder="Level Name" value={name} onChange={e => setName(e.target.value)} required />
            <button className="btn-primary" type="submit">Add Level</button>
          </form>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            {levels.map(l => (
              <li key={l.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '0.5rem', borderBottom: '1px solid var(--border-color)' }}>
                <span>{l.name}</span>
                <button onClick={() => deleteLevel(l.id).then(fetchLevels)} style={{ color: 'var(--danger-color)', background: 'none' }}><Trash2 size={16}/></button>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
};

const AdminChapters = () => {
  const [levels, setLevels] = useState([]);
  const [selectedLevel, setSelectedLevel] = useState('');
  const [chapters, setChapters] = useState([]);
  const [name, setName] = useState('');

  useEffect(() => { 
    getFaculties().then(fRes => {
      // Need levels across all faculties for simplicity, or we can just fetch all levels
      // For a quick hack, pass no faculty_id if your backend allows, otherwise fetch in loop.
      // Wait, our backend endpoint `/levels/?faculty_id=` returns all if no id provides!
      getLevels('').then(lRes => setLevels(lRes.data));
    }); 
  }, []);
  
  const fetchChapters = () => {
    if (selectedLevel) getChapters(selectedLevel).then(res => setChapters(res.data));
  };
  useEffect(() => { fetchChapters(); }, [selectedLevel]);

  const handleAdd = (e) => {
    e.preventDefault();
    createChapter({ name, level: selectedLevel }).then(() => {
      setName('');
      fetchChapters();
    });
  };

  return (
    <div>
      <h3>Manage Chapters</h3>
      <div className="form-group" style={{ marginBottom: '1rem' }}>
        <select value={selectedLevel} onChange={e => setSelectedLevel(e.target.value)}>
          <option value="">-- Select Level --</option>
          {levels.map(l => <option key={l.id} value={l.id}>{l.name} ({l.faculty})</option>)}
        </select>
      </div>

      {selectedLevel && (
        <>
          <form onSubmit={handleAdd} style={{ display: 'flex', gap: '0.5rem', marginBottom: '1.5rem' }}>
            <input style={{ padding: '0.5rem', flex: 1, borderRadius: '6px' }} placeholder="Chapter Name" value={name} onChange={e => setName(e.target.value)} required />
            <button className="btn-primary" type="submit">Add Chapter</button>
          </form>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            {chapters.map(c => (
              <li key={c.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '0.5rem', borderBottom: '1px solid var(--border-color)' }}>
                <span>{c.name}</span>
                <button onClick={() => deleteChapter(c.id).then(fetchChapters)} style={{ color: 'var(--danger-color)', background: 'none' }}><Trash2 size={16}/></button>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
};

const AdminQuestions = () => {
  const [chapters, setChapters] = useState([]);
  const [selectedChapter, setSelectedChapter] = useState('');
  const [questions, setQuestions] = useState([]);
  
  const [qText, setQText] = useState('');
  const [optA, setOptA] = useState('');
  const [optB, setOptB] = useState('');
  const [optC, setOptC] = useState('');
  const [optD, setOptD] = useState('');
  const [correctAns, setCorrectAns] = useState('A');
  const [exp, setExp] = useState('');

  useEffect(() => { getChapters('').then(res => setChapters(res.data)); }, []);

  const fetchQuestions = () => {
    if (selectedChapter) getQuestions(selectedChapter).then(res => setQuestions(res.data));
  };
  useEffect(() => { fetchQuestions(); }, [selectedChapter]);

  const handleAdd = (e) => {
    e.preventDefault();
    createQuestion({
      chapter: selectedChapter,
      question_text: qText,
      option_a: optA,
      option_b: optB,
      option_c: optC,
      option_d: optD,
      correct_answer: correctAns,
      explanation: exp
    }).then(() => {
      setQText(''); setOptA(''); setOptB(''); setOptC(''); setOptD(''); setExp('');
      fetchQuestions();
    });
  };

  return (
    <div>
      <h3>Manage Questions</h3>
      <div className="form-group" style={{ marginBottom: '1rem' }}>
        <select value={selectedChapter} onChange={e => setSelectedChapter(e.target.value)}>
          <option value="">-- Select Chapter --</option>
          {chapters.map(c => <option key={c.id} value={c.id}>{c.name}</option>)}
        </select>
      </div>

      {selectedChapter && (
        <>
          <form onSubmit={handleAdd} style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', marginBottom: '2rem', padding: '1rem', border: '1px solid var(--border-color)', borderRadius: '8px' }}>
            <textarea placeholder="Question Text" value={qText} onChange={e=>setQText(e.target.value)} required style={{ padding: '0.5rem', width: '100%', borderRadius: '6px' }} />
            <input placeholder="Option A" value={optA} onChange={e=>setOptA(e.target.value)} required style={{ padding: '0.5rem', borderRadius: '6px' }} />
            <input placeholder="Option B" value={optB} onChange={e=>setOptB(e.target.value)} required style={{ padding: '0.5rem', borderRadius: '6px' }} />
            <input placeholder="Option C" value={optC} onChange={e=>setOptC(e.target.value)} required style={{ padding: '0.5rem', borderRadius: '6px' }} />
            <input placeholder="Option D" value={optD} onChange={e=>setOptD(e.target.value)} required style={{ padding: '0.5rem', borderRadius: '6px' }} />
            
            <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
              <label>Correct Answer:</label>
              <select value={correctAns} onChange={e=>setCorrectAns(e.target.value)} style={{ width: 'auto', marginTop: 0 }}>
                <option value="A">A</option>
                <option value="B">B</option>
                <option value="C">C</option>
                <option value="D">D</option>
              </select>
            </div>
            
            <textarea placeholder="Explanation (optional)" value={exp} onChange={e=>setExp(e.target.value)} style={{ padding: '0.5rem', width: '100%', borderRadius: '6px' }} />
            
            <button className="btn-primary" type="submit" style={{ marginTop: '0.5rem'}}>Add Question</button>
          </form>

          <ul style={{ listStyle: 'none', padding: 0 }}>
            {questions.map(q => (
              <li key={q.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '1rem', borderBottom: '1px solid var(--border-color)' }}>
                <span>{q.question_text}</span>
                <button onClick={() => deleteQuestion(q.id).then(fetchQuestions)} style={{ color: 'var(--danger-color)', background: 'none' }}><Trash2 size={16}/></button>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
};


export default function AdminDashboard() {
  const [activeTab, setActiveTab] = useState('faculties');

  const tabStyle = (tab) => ({
    padding: '0.75rem 1rem',
    cursor: 'pointer',
    borderBottom: activeTab === tab ? '2px solid var(--primary-color)' : '2px solid transparent',
    color: activeTab === tab ? 'var(--primary-color)' : 'var(--text-secondary)',
    fontWeight: activeTab === tab ? 'bold' : 'normal'
  });

  return (
    <div className="card animate-fade-in" style={{ padding: '0' }}>
      <div style={{ display: 'flex', background: 'var(--bg-dark)', borderBottom: '1px solid var(--border-color)' }}>
        <div style={tabStyle('faculties')} onClick={() => setActiveTab('faculties')}>Faculties</div>
        <div style={tabStyle('levels')} onClick={() => setActiveTab('levels')}>Levels</div>
        <div style={tabStyle('chapters')} onClick={() => setActiveTab('chapters')}>Chapters</div>
        <div style={tabStyle('questions')} onClick={() => setActiveTab('questions')}>Questions</div>
      </div>
      
      <div style={{ padding: '2rem' }}>
        {activeTab === 'faculties' && <AdminFaculties />}
        {activeTab === 'levels' && <AdminLevels />}
        {activeTab === 'chapters' && <AdminChapters />}
        {activeTab === 'questions' && <AdminQuestions />}
      </div>
    </div>
  );
}

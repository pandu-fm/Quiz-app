import React, { useState, useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { getQuestions, getCombinedQuestions } from '../api';
import { ChevronLeft, ChevronRight, RefreshCw, CheckCircle2, Clock } from 'lucide-react';

export default function Practice() {
  const location = useLocation();
  const navigate = useNavigate();

  const [questions, setQuestions] = useState(location.state?.questions || []);
  const [chunkIndex, setChunkIndex] = useState(location.state?.chunkIndex || 0);
  const CHUNK_SIZE = 20;

  const [currentIndex, setCurrentIndex] = useState(0);
  const [answers, setAnswers] = useState({});
  const [loading, setLoading] = useState(!location.state?.questions);

  const queryParams = new URLSearchParams(location.search);
  const mode = queryParams.get('mode');
  const levelId = queryParams.get('level_id');
  const chapterId = queryParams.get('chapter_id');

  useEffect(() => {
    if (questions.length > 0) return;
    setLoading(true);
    const fetchQuestions = mode === 'combined' 
      ? getCombinedQuestions(levelId) 
      : getQuestions(chapterId);

    fetchQuestions.then(res => {
      setQuestions(res.data);
      setLoading(false);
    }).catch(err => {
      console.error(err);
      setLoading(false);
    });
  }, [mode, levelId, chapterId]);

  const handleSelectOption = (qId, optionKey) => {
    setAnswers(prev => ({ ...prev, [qId]: optionKey }));
  };

  const handleNext = () => {
    if (currentIndex < questions.length - 1) {
      setCurrentIndex(curr => curr + 1);
    }
  };

  const handlePrev = () => {
    if (currentIndex > 0) {
      setCurrentIndex(curr => curr - 1);
    }
  };

  const startFresh = () => {
    setAnswers({});
    setCurrentIndex(0);
  };

  const handleChunkChange = (e) => {
    setChunkIndex(Number(e.target.value));
    setCurrentIndex(0);
    setAnswers({});
  };

  const submitAttempt = () => {
    navigate('/results', { state: { levelId, answers, questions, chunkIndex } });
  };

  if (loading) return <div style={{ textAlign: 'center', padding: '3rem' }}>Loading questions...</div>;
  if (questions.length === 0) return <div style={{ textAlign: 'center', padding: '3rem' }}>No questions available for this selection.</div>;

  const subsetQuestions = questions.slice(chunkIndex * CHUNK_SIZE, (chunkIndex + 1) * CHUNK_SIZE);
  const currentQ = subsetQuestions[currentIndex];
  
  if (!currentQ) return <div style={{ textAlign: 'center', padding: '3rem' }}>You have completed all questions in this set.</div>;

  const selectedOption = answers[currentQ.id];

  const options = [
    { key: 'A', text: currentQ.option_a },
    { key: 'B', text: currentQ.option_b },
    { key: 'C', text: currentQ.option_c },
    { key: 'D', text: currentQ.option_d },
  ];

  const numChunks = Math.ceil(questions.length / CHUNK_SIZE);
  const chunkOptions = Array.from({ length: numChunks }, (_, i) => i);

  const answeredCount = Object.keys(answers).filter(key => subsetQuestions.some(sq => sq.id === parseInt(key))).length;
  const progressPercent = (answeredCount / subsetQuestions.length) * 100;
  const strokeDashoffset = 283 - (283 * progressPercent) / 100; 

  return (
    <div className="practice-container animate-fade-in">
      <div className="practice-top-bar">
        <div className="timer-section">
          <Clock size={24} className="timer-icon" />
          <div className="timer-text">
            <span className="timer-label">Time remaining</span>
            <span className="timer-value">14:44:00</span>
          </div>
        </div>
        
        <div className="submit-section">
           <select value={chunkIndex} onChange={handleChunkChange} className="chunk-selector">
              {chunkOptions.map(i => <option key={i} value={i}>Part {i + 1}</option>)}
           </select>
           <button className="btn-submit" onClick={submitAttempt}>Submit</button>
        </div>
      </div>

      <div className="practice-content-area">
        <div className="question-col">
          <div className="question-header">
            Question {currentIndex + 1} of {subsetQuestions.length}
          </div>
          <div className="question-text">
            {currentQ.question_text}
          </div>
          
          <div className="options-grid">
            {options.map(opt => (
              <label key={opt.key} className={`option-card ${selectedOption === opt.key ? 'selected' : ''}`}>
                <input 
                  type="radio" 
                  name={`question-${currentQ.id}`} 
                  value={opt.key}
                  checked={selectedOption === opt.key}
                  onChange={() => handleSelectOption(currentQ.id, opt.key)}
                  className="hidden-radio"
                />
                <span className="opt-letter">{opt.key}.</span>
                <span className="opt-text">{opt.text}</span>
              </label>
            ))}
          </div>
        </div>

        <div className="progress-col">
          <div className="circular-progress">
             <svg width="140" height="140" viewBox="0 0 120 120">
               <circle cx="60" cy="60" r="45" fill="none" stroke="#e5e7eb" strokeWidth="10" />
               <circle cx="60" cy="60" r="45" fill="none" stroke="var(--primary-color)" strokeWidth="10" 
                 strokeDasharray="283" strokeDashoffset={strokeDashoffset} 
                 transform="rotate(-90 60 60)" strokeLinecap="round" style={{ transition: 'stroke-dashoffset 0.5s ease' }} />
             </svg>
             <div className="progress-text">
               <span className="prog-num">{answeredCount}</span>/{subsetQuestions.length}
             </div>
          </div>
        </div>
      </div>

      <div className="practice-pagination">
        <button className="btn-page-nav" onClick={handlePrev} disabled={currentIndex === 0}>Prev</button>
        <div className="page-numbers">
           {subsetQuestions.map((q, idx) => {
              const isCurrent = idx === currentIndex;
              return (
                 <button 
                  key={idx} 
                  className={`page-num ${isCurrent ? 'current' : ''}`}
                  onClick={() => setCurrentIndex(idx)}
                 >
                   {idx + 1}
                 </button>
              );
           })}
        </div>
        <button className="btn-page-nav" onClick={handleNext} disabled={currentIndex === subsetQuestions.length - 1}>Next</button>
      </div>
    </div>
  );
}

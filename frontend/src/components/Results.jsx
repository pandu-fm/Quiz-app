import React, { useState, useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { submitAttempt } from '../api';
import { Home, ArrowLeft } from 'lucide-react';

export default function Results() {
  const { state } = useLocation();
  const navigate = useNavigate();
  const [resultData, setResultData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [showOnlyWrong, setShowOnlyWrong] = useState(false);

  useEffect(() => {
    if (!state || !state.levelId || !state.answers || !state.questions) {
      navigate('/');
      return;
    }

    const CHUNK_SIZE = 20;
    const chunkIdx = state.chunkIndex || 0;
    const subsetQuestions = state.questions.slice(chunkIdx * CHUNK_SIZE, (chunkIdx + 1) * CHUNK_SIZE);
    const questionIds = subsetQuestions.map(q => q.id);

    submitAttempt(state.levelId, state.answers, questionIds)
      .then(res => {
        setResultData(res.data);
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
        alert('Failed to submit results');
      });
  }, [state, navigate]);

  if (loading) return <div style={{ textAlign: 'center', padding: '3rem' }}>Evaluating your attempt...</div>;
  if (!resultData) return <div style={{ textAlign: 'center', padding: '3rem' }}>Evaluating error.</div>;

  const { questions, answers: userAnswers, chunkIndex = 0 } = state;
  const { score, total, correct_answers, explanations } = resultData;

  const CHUNK_SIZE = 20;
  const subsetQuestions = questions.slice(chunkIndex * CHUNK_SIZE, (chunkIndex + 1) * CHUNK_SIZE);
  const hasMore = (chunkIndex + 1) * CHUNK_SIZE < questions.length;

  const percentage = Math.round((score / total) * 100) || 0;

  const handleNextQuestions = () => {
    navigate('/practice', { state: { questions, chunkIndex: chunkIndex + 1 } });
  };

  return (
    <div className="card animate-fade-in" style={{ padding: '0', overflow: 'hidden' }}>
      <div className="result-summary">
        <h2 style={{ marginBottom: '1rem' }}>Test Completed</h2>
        <div className="score-display">
          {score} <span style={{ fontSize: '2rem', color: 'var(--text-secondary)' }}>/ {total}</span>
        </div>
        <p style={{ marginTop: '0.5rem', fontSize: '1.25rem', color: 'var(--text-secondary)' }}>
          {percentage}% Correct
        </p>
      </div>

      <div style={{ padding: '2rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem', paddingBottom: '0.5rem', borderBottom: '1px solid var(--border-color)' }}>
          <h3 style={{ margin: 0 }}>Review Answers</h3>
          <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', cursor: 'pointer', fontSize: '0.9rem', color: 'var(--text-secondary)' }}>
            <input 
              type="checkbox" 
              checked={showOnlyWrong} 
              onChange={(e) => setShowOnlyWrong(e.target.checked)} 
              style={{ accentColor: 'var(--primary-color)' }}
            />
            Show only wrong answers
          </label>
        </div>
        
        {subsetQuestions.map((q, idx) => {
          const uAns = userAnswers[q.id];
          const cAns = correct_answers[q.id];
          const isCorrect = uAns === cAns;

          if (showOnlyWrong && isCorrect) return null;
          
          return (
            <div key={q.id} className={`result-item ${isCorrect ? 'correct' : 'incorrect'} animate-fade-in`} style={{ animationDelay: `${idx * 0.1}s` }}>
              <div style={{ fontSize: '1.1rem', marginBottom: '0.5rem', fontWeight: '500' }}>
                {(chunkIndex * CHUNK_SIZE) + idx + 1}. {q.question_text}
              </div>
              
              <div style={{ marginBottom: '1rem' }}>
                <ul style={{ listStyleType: 'none', paddingLeft: 0, marginTop: '0.5rem', display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                  {['A', 'B', 'C', 'D'].map(opt => {
                    const isUserAns = uAns === opt;
                    const isCorrectAns = cAns === opt;
                    
                    let bg = 'var(--bg-dark)';
                    let border = '1px solid var(--border-color)';
                    let marker = '';

                    if (isCorrectAns) {
                      bg = 'rgba(16, 185, 129, 0.1)';
                      border = '1px solid var(--success-color)';
                      marker = uAns === opt ? ' (Your correct answer)' : ' (Correct answer)';
                    } else if (isUserAns && !isCorrectAns) {
                      bg = 'rgba(239, 68, 68, 0.1)';
                      border = '1px solid var(--danger-color)';
                      marker = ' (Your wrong answer)';
                    }

                    return (
                      <li key={opt} style={{ padding: '0.75rem', backgroundColor: bg, border, borderRadius: '6px', fontSize: '0.95rem' }}>
                        <strong>{opt}.</strong> {q[`option_${opt.toLowerCase()}`]}
                        <span style={{ fontWeight: 'bold', marginLeft: '0.5rem', color: isCorrectAns ? 'var(--success-color)' : 'var(--danger-color)' }}>
                          {marker}
                        </span>
                      </li>
                    );
                  })}
                </ul>
              </div>
              
              {!uAns && (
                <div style={{ marginBottom: '0.5rem', color: 'var(--text-secondary)' }}>
                  <em>You skipped this question.</em>
                </div>
              )}
              
              {explanations && explanations[q.id] && (
                <div className="explanation">
                  <strong>Explanation:</strong> {explanations[q.id]}
                </div>
              )}
            </div>
          );
        })}

        <div style={{ display: 'flex', justifyContent: 'center', gap: '1rem', marginTop: '3rem' }}>
          <button className="btn-secondary" onClick={() => navigate('/')} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', padding: '0.75rem 1.5rem' }}>
            <Home size={18} /> Back to Dashboard
          </button>
          {hasMore && (
            <button className="btn-primary" onClick={handleNextQuestions} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', padding: '0.75rem 1.5rem' }}>
              Next 20 Questions
            </button>
          )}
        </div>
      </div>
    </div>
  );
}

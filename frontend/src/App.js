import React, { useState } from 'react';
import './App.css';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [profile, setProfile] = useState({
    school: '',
    major: '',
    gpa: '',
    ethnicity: '',
    year: '',
    interests: ''
  });
  
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [calendarLoading, setCalendarLoading] = useState(false);
  const [message, setMessage] = useState('');
  const [thinkingSteps, setThinkingSteps] = useState([]);

  const handleInputChange = (field, value) => {
    setProfile({ ...profile, [field]: value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage('');
    setResults(null);
    setThinkingSteps([]);
    
    // Simulate agent thinking steps
    const scholarshipNames = [
      'Boeing STEM Scholarship',
      'Google CS Capacity Award', 
      'UNCF STEM Scholars',
      'TMCF Leadership Scholarship',
      'Microsoft Tuition Scholarship',
      'Bold.org Essay Contest',
      'Thurgood Marshall Achievement Award',
      'ScholarshipOwl Random Drawing'
    ];
    
    // Show thinking process
    let stepIndex = 0;
    const thinkingInterval = setInterval(() => {
      if (stepIndex < scholarshipNames.length) {
        setThinkingSteps(prev => [...prev, {
          scholarship: scholarshipNames[stepIndex],
          status: 'analyzing',
          timestamp: Date.now()
        }]);
        
        setTimeout(() => {
          setThinkingSteps(prev => prev.map((step, idx) => 
            idx === stepIndex ? {...step, status: 'complete'} : step
          ));
        }, 300);
        
        stepIndex++;
      }
    }, 400);
    
    try {
      const response = await fetch(`${API_BASE_URL}/api/match-scholarships`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...profile,
          gpa: parseFloat(profile.gpa)
        })
      });
      
      clearInterval(thinkingInterval);
      
      if (!response.ok) {
        throw new Error('Failed to fetch scholarships');
      }
      
      const data = await response.json();
      setResults(data.scholarships);
      setMessage(data.message || `Found ${data.count} matching scholarships!`);
    } catch (error) {
      clearInterval(thinkingInterval);
      console.error('Error:', error);
      setMessage('❌ Failed to fetch scholarships. Make sure the backend is running.');
    }
    
    setLoading(false);
    setThinkingSteps([]);
  };

  const addToGoogleCalendar = async () => {
    if (!results || results.length === 0) {
      alert('No scholarships to add to calendar');
      return;
    }

    setCalendarLoading(true);
    setMessage('');

    try {
      const response = await fetch(`${API_BASE_URL}/api/add-to-calendar`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ scholarships: results })
      });

      const data = await response.json();

      if (response.ok) {
        setMessage(`✅ ${data.message}`);
        alert(`Successfully added ${data.results.success.length} scholarships to your Google Calendar!`);
      } else {
        throw new Error(data.detail || 'Failed to add to calendar');
      }
    } catch (error) {
      console.error('Calendar error:', error);
      setMessage(`❌ ${error.message}`);
      alert('Failed to add to Google Calendar. Make sure you\'ve set up credentials.json');
    }

    setCalendarLoading(false);
  };

  const getPriorityColor = (priority) => {
    const colors = {
      green: '#10b981',
      yellow: '#f59e0b',
      gray: '#6b7280'
    };
    return colors[priority?.toLowerCase()] || '#6b7280';
  };

  const getPriorityEmoji = (priority) => {
    const emojis = {
      green: '🟢',
      yellow: '🟡',
      gray: '⚪'
    };
    return emojis[priority?.toLowerCase()] || '⚪';
  };

  const sortedResults = results ? [...results].sort((a, b) => {
    // Sort by deadline
    return new Date(a.deadline) - new Date(b.deadline);
  }) : [];

  const groupedByPriority = {
    green: sortedResults.filter(s => s.priority?.toLowerCase() === 'green'),
    yellow: sortedResults.filter(s => s.priority?.toLowerCase() === 'yellow'),
    gray: sortedResults.filter(s => s.priority?.toLowerCase() === 'gray')
  };

  return (
    <div className="App">
      <header className="header">
        <h1>🎓 ScholarBuddy Pro</h1>
        <p className="tagline">Your AI Scholarship Operations Agent</p>
        <p className="powered-by">Powered by NVIDIA Nemotron</p>
      </header>

      <div className="container">
        <div className="form-section">
          <h2>Tell Us About You</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label>🏫 School</label>
              <input
                type="text"
                placeholder="e.g., Howard University"
                value={profile.school}
                onChange={(e) => handleInputChange('school', e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>📚 Major</label>
              <input
                type="text"
                placeholder="e.g., Computer Science"
                value={profile.major}
                onChange={(e) => handleInputChange('major', e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>📊 GPA</label>
              <input
                type="number"
                step="0.01"
                min="0"
                max="4.0"
                placeholder="e.g., 3.6"
                value={profile.gpa}
                onChange={(e) => handleInputChange('gpa', e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>👤 Ethnicity / Demographics</label>
              <input
                type="text"
                placeholder="e.g., Ethiopian / Black"
                value={profile.ethnicity}
                onChange={(e) => handleInputChange('ethnicity', e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>🎓 Year</label>
              <input
                type="text"
                placeholder="e.g., Sophomore"
                value={profile.year}
                onChange={(e) => handleInputChange('year', e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>💡 Interests</label>
              <input
                type="text"
                placeholder="e.g., AI, community work, robotics"
                value={profile.interests}
                onChange={(e) => handleInputChange('interests', e.target.value)}
                required
              />
            </div>

            <button type="submit" className="submit-button" disabled={loading}>
              {loading ? '🔄 Analyzing Your Profile...' : '🚀 Generate My Scholarship Plan'}
            </button>
          </form>
        </div>

        {thinkingSteps.length > 0 && (
          <div className="agent-thinking-panel">
            <h3>🤖 Agent Working...</h3>
            <div className="thinking-steps">
              {thinkingSteps.map((step, idx) => (
                <div key={idx} className={`thinking-step ${step.status}`}>
                  {step.status === 'analyzing' && <span className="spinner">⟳</span>}
                  {step.status === 'complete' && <span className="checkmark">✓</span>}
                  <span className="step-text">
                    {step.status === 'analyzing' ? 'Analyzing' : 'Analyzed'} {step.scholarship}...
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}

        {message && (
          <div className={`message ${message.includes('❌') ? 'error' : 'success'}`}>
            {message}
          </div>
        )}

        {results && results.length > 0 && (
          <div className="results-section">
            <div className="total-potential">
              <h2>💰 Total Potential</h2>
              <div className="total-amount">
                ${results.reduce((sum, s) => {
                  const amount = s.amount?.replace(/[$,]/g, '') || '0';
                  return sum + parseInt(amount);
                }, 0).toLocaleString()}
              </div>
              <p>in scholarship opportunities matched to your profile</p>
            </div>

            <div className="results-header">
              <h2>📅 Your Personalized Scholarship Calendar</h2>
              <p className="results-subtitle">
                Found {results.length} scholarships matched to your profile by NVIDIA Nemotron
              </p>
              <button 
                onClick={addToGoogleCalendar} 
                className="calendar-button"
                disabled={calendarLoading}
              >
                {calendarLoading ? '⏳ Adding to Calendar...' : `📅 Add All ${results.length} to Google Calendar`}
              </button>
            </div>

            <div className="priority-legend">
              <div className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: '#10b981' }}></span>
                <span><strong>Green:</strong> Must Apply - You're the ideal candidate</span>
              </div>
              <div className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: '#f59e0b' }}></span>
                <span><strong>Yellow:</strong> Competitive - Apply, but don't overinvest</span>
              </div>
              <div className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: '#6b7280' }}></span>
                <span><strong>Gray:</strong> Lottery - Low priority, vague criteria</span>
              </div>
            </div>

            {['green', 'yellow', 'gray'].map(priority => {
              const scholarships = groupedByPriority[priority];
              if (scholarships.length === 0) return null;

              return (
                <div key={priority} className="priority-group">
                  <h3 className="priority-header">
                    {getPriorityEmoji(priority)} {priority.toUpperCase()} Priority
                    <span className="count-badge">{scholarships.length}</span>
                  </h3>
                  
                  {scholarships.map((scholarship, idx) => (
                    <div 
                      key={idx} 
                      className="scholarship-card"
                      style={{ borderLeft: `5px solid ${getPriorityColor(scholarship.priority)}` }}
                    >
                      <div className="card-header">
                        <h3>{scholarship.scholarship_name}</h3>
                        <span 
                          className="priority-badge"
                          style={{ backgroundColor: getPriorityColor(scholarship.priority) }}
                        >
                          {scholarship.priority?.toUpperCase()}
                        </span>
                      </div>
                      
                      <div className="card-meta">
                        <span className="deadline">📆 Deadline: {scholarship.deadline}</span>
                        <span className="amount">💰 {scholarship.amount}</span>
                      </div>

                      <div className="card-body">
                        {scholarship.agent_reasoning && (
                          <div className="agent-reasoning-section">
                            <strong>🤖 Agent Reasoning Process:</strong>
                            <div className="reasoning-box">
                              {scholarship.agent_reasoning}
                            </div>
                          </div>
                        )}

                        <div className="info-section">
                          <strong>Why You're a Fit:</strong>
                          <p>{scholarship.fit_reason}</p>
                        </div>

                        {scholarship.competition_level && (
                          <div className="info-section">
                            <strong>📊 Competition Level:</strong>
                            <p>
                              <span className={`competition-badge ${scholarship.competition_level?.toLowerCase()}`}>
                                {scholarship.competition_level}
                              </span>
                              {scholarship.competition_reasoning}
                            </p>
                          </div>
                        )}

                        <div className="info-section">
                          <strong>⏱️ Time Investment:</strong>
                          <p>
                            <span className={`effort-badge ${scholarship.effort_level}`}>
                              {scholarship.estimated_hours || 'N/A'}
                            </span>
                            {scholarship.time_breakdown || scholarship.effort_description}
                          </p>
                        </div>

                        {scholarship.essay_brainstorm && (
                          <div className="info-section essay-section">
                            <strong>💡 Essay Talking Points:</strong>
                            <p className="essay-brainstorm">{scholarship.essay_brainstorm}</p>
                          </div>
                        )}

                        {scholarship.document_checklist && scholarship.document_checklist.length > 0 && (
                          <div className="info-section checklist-section">
                            <strong>📋 Application Checklist:</strong>
                            <ul className="document-checklist">
                              {scholarship.document_checklist.map((doc, i) => (
                                <li key={i}>
                                  <span className="checkbox">☐</span> {doc}
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}

                        <div className="info-section">
                          <strong>✅ First Step:</strong>
                          <p className="next-action">{scholarship.next_action}</p>
                        </div>
                      </div>

                      <a 
                        href={scholarship.url} 
                        target="_blank" 
                        rel="noopener noreferrer"
                        className="apply-link"
                      >
                        Apply Now →
                      </a>
                    </div>
                  ))}
                </div>
              );
            })}
          </div>
        )}

        {results && results.length === 0 && (
          <div className="no-results">
            <h3>No scholarships matched your profile</h3>
            <p>Try adjusting your profile information or check back later for new opportunities.</p>
          </div>
        )}
      </div>

      <footer className="footer">
        <p>Built for NVIDIA Hackathon - Agents for Impact Track 🚀</p>
      </footer>
    </div>
  );
}

export default App;


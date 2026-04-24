import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [input, setInput] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const chatEndRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [chatHistory]);

  const sendConsultation = async () => {
    if (!input) return;
    const userMsg = { role: 'patient', text: input };
    setChatHistory([...chatHistory, userMsg]);
    setLoading(true);

    try {
      const formData = new FormData();
      formData.append('message', input);
      formData.append('session_id', 'user_alaa_01');

      const res = await axios.post('http://127.0.0.1:8000/consult', formData);
      const doctorMsg = { role: 'doctor', text: res.data.reply };
      setChatHistory((prev) => [...prev, doctorMsg]);
    } catch (error) {
      console.error("Error connecting to backend");
    } finally {
      setLoading(false);
      setInput('');
    }
  };

  return (
    <div className="container">
      <aside className="sidebar">
        <div className="logo">HealthCare AI</div>
        <div className="patient-card">
          <h4>Patient Profile</h4>
          <p className="sidebar-text"><strong>Name:</strong> Alaa Abdallah</p>
          <p className="sidebar-text"><strong>Status:</strong> Online</p>
        </div>
      </aside>

      <main className="main-content">
        <header className="header">
          <div className="status-dot"></div>
          <h2>Dr. AI Specialist</h2>
        </header>

        <div className="chat-window">
          {chatHistory.map((msg, i) => (
            <div key={i} className={msg.role === 'patient' ? "user-row" : "ai-row"}>
              <div className={msg.role === 'patient' ? "user-bubble" : "ai-bubble"}>
                {msg.text}
              </div>
            </div>
          ))}
          {loading && <p>Doctor is analyzing...</p>}
          <div ref={chatEndRef} />
        </div>

        <footer className="input-area">
          <input 
            className="input-field"
            placeholder="Describe your symptoms..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && sendConsultation()}
          />
          <button onClick={sendConsultation} className="send-btn">Send</button>
        </footer>
      </main>
    </div>
  );
}

export default App;
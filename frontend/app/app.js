import React, { useState } from "react";
import "./App.css";

const domains = {
  Health: [
    { name: "Regression Agent", desc: "Analyze medical data and trends" },
    { name: "Prescription Agent", desc: "Recommend medicines" },
    { name: "Medical Record Agent", desc: "Retrieve patient data" }
  ],
  Finance: [
    { name: "Investment Agent", desc: "Provide stock and portfolio insights" },
    { name: "Loan Advisor Agent", desc: "Suggest loan options and EMI plans" },
    { name: "Tax Planner Agent", desc: "Optimize tax returns and deductions" }
  ],
  Education: [
    { name: "Study Planner Agent", desc: "Help create personalized study schedules" },
    { name: "Exam Helper Agent", desc: "Generate practice questions" },
    { name: "Course Recommender Agent", desc: "Suggest relevant courses" }
  ],
  "General AI": [
    { name: "Chat Agent", desc: "General conversational AI" },
    { name: "Summarizer Agent", desc: "Summarize documents or links" },
    { name: "Coding Assistant Agent", desc: "Help debug or write code" }
  ]
};

function App() {
  const [selectedDomain, setSelectedDomain] = useState(null);
  const [selectedAgent, setSelectedAgent] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;
    setMessages([...messages, { sender: "user", text: input }]);
    setInput("");
    // Simulated bot reply
    setTimeout(() => {
      setMessages(prev => [
        ...prev,
        { sender: "agent", text: `Reply from ${selectedAgent.name}: "${input}" processed.` }
      ]);
    }, 600);
  };

  return (
    <div className="app">
      <h1>Multi-Agent AI System</h1>

      {/* No domain selected */}
      {!selectedDomain && (
        <div className="card-grid">
          {Object.keys(domains).map(domain => (
            <div
              key={domain}
              className="card domain-card"
              onClick={() => setSelectedDomain(domain)}
            >
              <h2>{domain}</h2>
            </div>
          ))}
        </div>
      )}

      {/* Domain selected but no agent */}
      {selectedDomain && !selectedAgent && (
        <div>
          <button className="back" onClick={() => setSelectedDomain(null)}>← Back</button>
          <h2>{selectedDomain} Domain</h2>
          <div className="card-grid">
            {domains[selectedDomain].map(agent => (
              <div
                key={agent.name}
                className="card agent-card"
                onClick={() => setSelectedAgent(agent)}
              >
                <h3>{agent.name}</h3>
                <p>{agent.desc}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Agent chat interface */}
      {selectedAgent && (
        <div className="chat-box">
          <button className="back" onClick={() => setSelectedAgent(null)}>← Back</button>
          <h2>{selectedAgent.name}</h2>
          <p>{selectedAgent.desc}</p>

          <div className="chat-history">
            {messages.map((msg, i) => (
              <div key={i} className={`msg ${msg.sender}`}>
                <span>{msg.text}</span>
              </div>
            ))}
          </div>

          <div className="chat-input">
            <input
              type="text"
              value={input}
              onChange={e => setInput(e.target.value)}
              placeholder="Type your message..."
            />
            <button onClick={handleSend}>Send</button>
          </div>
        </div>
      )}
    </div>
  );
}
const themeToggle = document.getElementById("theme-toggle");

themeToggle.addEventListener("click", () => {
  document.body.classList.toggle("dark-mode");

  if (document.body.classList.contains("dark-mode")) {
    localStorage.setItem("theme", "dark");
    themeToggle.textContent = "☀️ Light Mode";
  } else {
    localStorage.setItem("theme", "light");
    themeToggle.textContent = "🌙 Dark Mode";
  }
});

if (localStorage.getItem("theme") === "dark") {
  document.body.classList.add("dark-mode");
  themeToggle.textContent = "☀️ Light Mode";
}

export default App;

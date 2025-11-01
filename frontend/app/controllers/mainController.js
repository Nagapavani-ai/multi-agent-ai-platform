// app/controllers/mainController.js

const domainContainer = document.getElementById("domain-container");
const agentContainer = document.getElementById("agent-container");
const chatContainer = document.getElementById("chat-container");
const chatBox = document.getElementById("chat-box");

const agentTitle = document.getElementById("agent-title");
const agentDesc = document.getElementById("agent-desc");

const chatInput = document.getElementById("chat-input");
const sendBtn = document.getElementById("send-btn");

let currentAgent = null;
let currentDomain = null;

function loadDomains() {
  const domains = AgentService.getDomains();
  domainContainer.innerHTML = "";
  domains.forEach(domain => {
    const card = document.createElement("div");
    card.className = "card domain-card";
    card.innerHTML = `<img src="${domain.icon}" alt="${domain.name}">
                      <h3>${domain.name}</h3>`;
    card.onclick = () => loadAgents(domain.name);
    domainContainer.appendChild(card);
  });
}

function loadAgents(domain) {
  currentDomain = domain;
  domainContainer.classList.add("hidden");
  agentContainer.classList.remove("hidden");
  agentContainer.innerHTML = "";

  const agents = AgentService.getAgents(domain);
  agents.forEach(agent => {
    const card = document.createElement("div");
    card.className = "card agent-card";
    card.innerHTML = `<h3>${agent.name}</h3><p>${agent.desc}</p>`;
    card.onclick = () => openChat(agent);
    agentContainer.appendChild(card);
  });
}

function openChat(agent) {
  currentAgent = agent;
  agentContainer.classList.add("hidden");
  chatContainer.classList.remove("hidden");
  chatBox.innerHTML = "";
  agentTitle.textContent = agent.name;
  agentDesc.textContent = agent.desc;

  // Detect agent type
  if (agent.type === "register") showRegistrationForm();
  else if (agent.type === "investment") showInvestmentForm();
  else if (agent.type === "loan") showLoanForm();
  else if (agent.type === "tax") showTaxForm();
  else showDefaultChat();
}

/* ===== Registration Form ===== */
function showRegistrationForm() {
  chatBox.innerHTML = `
    <div class="custom-form">
      <label>Full Name:</label>
      <input id="regName" placeholder="Enter your name">

      <label>Email (Gmail):</label>
      <input id="regEmail" type="email" placeholder="example@gmail.com">

      <label>${currentDomain} Requirement:</label>
      <input id="regNeed" placeholder="Describe your requirement">

      <button onclick="submitRegistration()">Register</button>
    </div>
  `;
  document.querySelector(".chat-input").classList.add("hidden");
}

function submitRegistration() {
  const name = document.getElementById("regName").value.trim();
  const email = document.getElementById("regEmail").value.trim();
  const need = document.getElementById("regNeed").value.trim();

  if (!name || !email || !need) {
    alert("Please fill all fields.");
    return;
  }

  if (!email.endsWith("@gmail.com")) {
    alert("Please enter a valid Gmail address.");
    return;
  }

  chatBox.innerHTML = `
    <div class="msg agent">
      <strong>Welcome to AI Service Platform, ${name}!</strong><br>
      Your registration for the <strong>${currentDomain}</strong> domain has been received.<br>
      We'll contact you soon at <em>${email}</em> about your requirement: "${need}".
    </div>
  `;
}

/* ===== Default Chat for Other Agents ===== */
function showDefaultChat() {
  document.querySelector(".chat-input").classList.remove("hidden");
}

/* ===== Finance Forms (unchanged) ===== */
function showInvestmentForm() {
  chatBox.innerHTML = `
    <div class="custom-form">
      <label>Investment Type:</label>
      <input id="investmentType" placeholder="Stocks, Mutual Funds, Crypto...">
      <label>Amount (USD):</label>
      <input id="investmentAmount" type="number" placeholder="e.g. 5000">
      <button onclick="processInvestment()">Analyze</button>
    </div>
  `;
  document.querySelector(".chat-input").classList.add("hidden");
}

function showLoanForm() {
  chatBox.innerHTML = `
    <div class="custom-form">
      <label>Loan Amount ($):</label>
      <input id="loanAmount" type="number" placeholder="e.g. 20000">
      <label>Interest Rate (%):</label>
      <input id="interestRate" type="number" placeholder="e.g. 8">
      <label>Tenure (Years):</label>
      <input id="loanTenure" type="number" placeholder="e.g. 5">
      <button onclick="calculateEMI()">Calculate EMI</button>
    </div>
  `;
  document.querySelector(".chat-input").classList.add("hidden");
}

function showTaxForm() {
  chatBox.innerHTML = `
    <div class="custom-form">
      <label>Annual Income ($):</label>
      <input id="annualIncome" type="number" placeholder="e.g. 65000">
      <label>Tax Deductions ($):</label>
      <input id="deductions" type="number" placeholder="e.g. 10000">
      <button onclick="calculateTax()">Estimate Tax</button>
    </div>
  `;
  document.querySelector(".chat-input").classList.add("hidden");
}

/* ===== Calculators ===== */
function processInvestment() {
  const type = document.getElementById("investmentType").value;
  const amount = parseFloat(document.getElementById("investmentAmount").value);
  if (!type || !amount) return alert("Please fill all fields.");
  const growth = amount * 1.15;
  chatBox.innerHTML += `<p class='msg agent'>Estimated value for ${type}: $${growth.toFixed(2)} (+15% growth)</p>`;
}

function calculateEMI() {
  const p = parseFloat(document.getElementById("loanAmount").value);
  const r = parseFloat(document.getElementById("interestRate").value) / 1200;
  const n = parseFloat(document.getElementById("loanTenure").value) * 12;
  if (!p || !r || !n) return alert("Please enter all details.");
  const emi = (p * r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1);
  chatBox.innerHTML += `<p class='msg agent'>Monthly EMI: $${emi.toFixed(2)} for ${n / 12} years.</p>`;
}

function calculateTax() {
  const income = parseFloat(document.getElementById("annualIncome").value);
  const deductions = parseFloat(document.getElementById("deductions").value) || 0;
  if (!income) return alert("Enter your income.");
  const taxable = Math.max(income - deductions, 0);
  const tax = taxable * 0.2;
  chatBox.innerHTML += `<p class='msg agent'>Estimated Tax: $${tax.toFixed(2)} on taxable income $${taxable.toFixed(2)}.</p>`;
}

/* ===== Navigation ===== */
document.getElementById("back-to-agents").onclick = () => {
  chatContainer.classList.add("hidden");
  agentContainer.classList.remove("hidden");
};

sendBtn.onclick = sendMessage;
chatInput.addEventListener("keypress", e => e.key === "Enter" && sendMessage());

function sendMessage() {
  const text = chatInput.value.trim();
  if (!text) return;
  const userMsg = document.createElement("div");
  userMsg.className = "msg user";
  userMsg.textContent = text;
  chatBox.appendChild(userMsg);
  chatInput.value = "";
  // If an agent/domain is selected, forward the query to the gateway backend
  const domainKey = (currentDomain || "").toLowerCase().replace(/[^a-z0-9]/g, "");

  // Default: local simulated reply
  const addLocalReply = replyText => {
    const botMsg = document.createElement("div");
    botMsg.className = "msg agent";
    botMsg.textContent = replyText;
    chatBox.appendChild(botMsg);
  };

  if (!domainKey) {
    // No domain — show simulated reply
    setTimeout(() => addLocalReply(`Reply from ${agentTitle.textContent}: "${text}" processed.`), 600);
    return;
  }

  const url = `http://127.0.0.1:5000/api/${domainKey}`;
  // POST JSON { query: <text> } to the gateway which proxies to the correct agent
  fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query: text })
  })
    .then(res => res.json())
    .then(data => {
      // Agents return { reply: "..." } structure (or arbitrary JSON). Try to display reply.
      const reply = (data && data.reply) || JSON.stringify(data);
      addLocalReply(reply);
    })
    .catch(err => {
      console.error("Agent request failed", err);
      addLocalReply("(error) Failed to reach agent — please ensure backend services are running.");
    });
}

/* ===== INIT ===== */
loadDomains();

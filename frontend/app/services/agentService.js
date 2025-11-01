const AgentService = {
  getDomains: () => [
    { name: "Health"},
    { name: "Finance" },
    { name: "Education" },
    { name: "General AI" },
    { name: "Agriculture" },
    { name: "Real Estate" },
    { name: "E-Commerce"},
    { name: "Travel & Tourism" },
    { name: "Human Resources" },
    { name: "Cybersecurity"},
    { name: "Manufacturing" },
    { name: "Legal & Compliance" },
    { name: "Energy & Environment" },
    { name: "Entertainment & Media" },
    { name: "Transportation & Logistics" },
    { name: "Telecommunications" },
    { name: "Research & Development"},
    { name: "Sports & Athletics" },
    { name: "Retail" },
    { name: "Hospitality" },
  ],

  getAgents: (domain) => {
    const agents = {
      // ------------------ HEALTH ------------------
      Health: [
        { name: "Registration Agent", desc: "Register for AI Health Services", type: "register" },
        { name: "Symptom Checker", desc: "Predict diseases from symptoms" },
        { name: "Prescription Advisor", desc: "Suggest medicines and dosages" },
        { name: "Fitness Coach", desc: "Create personalized fitness routines" },
        { name: "Diet Planner", desc: "Recommend meal plans for health goals" },
        { name: "Mental Health Support", desc: "Provide stress and emotional guidance" },
        { name: "Medical Records Agent", desc: "Manage and organize patient data" },
        { name: "Appointment Scheduler", desc: "Book medical appointments" },
        { name: "Health Risk Predictor", desc: "Predict chronic disease likelihood" },
        { name: "Insurance Claim Assistant", desc: "Assist with insurance processing" },
      ],

      // ------------------ FINANCE ------------------
      Finance: [
        { name: "Registration Agent", desc: "Register for AI Finance Services", type: "register" },
        { name: "Loan Advisor", desc: "Recommend suitable loan options" },
        { name: "Investment Advisor", desc: "Suggest stock and crypto investments" },
        { name: "Tax Planner", desc: "Help optimize tax filings" },
        { name: "Expense Tracker", desc: "Categorize and analyze expenses" },
        { name: "Budget Forecaster", desc: "Predict next month’s financial trends" },
        { name: "Retirement Planner", desc: "Plan long-term savings goals" },
        { name: "Insurance Advisor", desc: "Compare and suggest insurance plans" },
        { name: "Fraud Detection Agent", desc: "Identify suspicious transactions" },
        { name: "Credit Score Analyzer", desc: "Track and improve credit health" },
      ],

      // ------------------ EDUCATION ------------------
      Education: [
        { name: "Registration Agent", desc: "Register for AI Education Services", type: "register" },
        { name: "Study Planner", desc: "Create daily study plans" },
        { name: "Exam Helper", desc: "Generate quizzes and mock tests" },
        { name: "Course Recommender", desc: "Find best online learning options" },
        { name: "Assignment Assistant", desc: "Help with research and formatting" },
        { name: "Research Summarizer", desc: "Summarize long academic papers" },
        { name: "Career Guidance Agent", desc: "Suggest courses for career paths" },
        { name: "Language Tutor", desc: "Teach new languages interactively" },
        { name: "Scholarship Finder", desc: "Find scholarships for students" },
        { name: "Exam Performance Tracker", desc: "Analyze test results" },
      ],

      // ------------------ GENERAL AI ------------------
      "General AI": [
        { name: "Registration Agent", desc: "Register for AI General Services", type: "register" },
        { name: "Chat Assistant", desc: "Answer general questions conversationally" },
        { name: "Summarizer Agent", desc: "Summarize documents and text" },
        { name: "Translator Agent", desc: "Translate between global languages" },
        { name: "Email Writer", desc: "Generate professional email drafts" },
        { name: "Code Debugger", desc: "Help identify and fix code bugs" },
        { name: "Resume Builder", desc: "Design personalized resumes" },
        { name: "Sentiment Analyzer", desc: "Detect tone and emotions in text" },
        { name: "Idea Brainstormer", desc: "Generate creative ideas for projects" },
        { name: "Image Generator", desc: "Create AI-based images" },
      ],

      // ------------------ AGRICULTURE ------------------
      Agriculture: [
        { name: "Registration Agent", desc: "Register for AI Agriculture Services", type: "register" },
        { name: "Crop Predictor", desc: "Forecast yield based on soil and weather" },
        { name: "Soil Analyzer", desc: "Detect soil fertility and nutrients" },
        { name: "Weather Advisor", desc: "Predict rainfall and temperature" },
        { name: "Fertilizer Recommender", desc: "Suggest fertilizers for crops" },
        { name: "Pest Detection Agent", desc: "Identify pests using images" },
        { name: "Market Price Tracker", desc: "Track commodity market rates" },
        { name: "Irrigation Planner", desc: "Suggest irrigation frequency" },
        { name: "Farm Expense Tracker", desc: "Manage farm budgets" },
        { name: "Harvest Scheduler", desc: "Recommend ideal harvest periods" },
      ],

      // ------------------ REAL ESTATE ------------------
      "Real Estate": [
        { name: "Registration Agent", desc: "Register for AI Real Estate Services", type: "register" },
        { name: "Property Valuation", desc: "Estimate property value" },
        { name: "Mortgage Calculator", desc: "Compute EMI and mortgage plans" },
        { name: "Rent Estimator", desc: "Calculate rental value of property" },
        { name: "Investment Advisor", desc: "Identify profitable real estate areas" },
        { name: "Neighborhood Analyzer", desc: "Score safety and amenities nearby" },
        { name: "Document Validator", desc: "Verify legal property documents" },
        { name: "Agent Finder", desc: "Find verified property dealers" },
        { name: "Renovation Planner", desc: "Plan home renovation costs" },
        { name: "Real Estate Trend Analyzer", desc: "Forecast property demand" },
      ],

      // ------------------ E-COMMERCE ------------------
      "E-Commerce": [
        { name: "Registration Agent", desc: "Register for AI E-Commerce Services", type: "register" },
        { name: "Product Recommender", desc: "Recommend best products" },
        { name: "Price Tracker", desc: "Track price changes on marketplaces" },
        { name: "Review Analyzer", desc: "Analyze customer feedback" },
        { name: "Order Tracker", desc: "Track delivery status" },
        { name: "Return Manager", desc: "Assist with refunds and returns" },
        { name: "Deal Finder", desc: "Identify trending offers" },
        { name: "Customer Support Bot", desc: "Handle FAQs and queries" },
        { name: "Inventory Assistant", desc: "Monitor stock availability" },
        { name: "Sales Forecast Agent", desc: "Predict next month’s sales" },
      ],

      // ------------------ TRAVEL ------------------
      "Travel & Tourism": [
        { name: "Registration Agent", desc: "Register for AI Travel Services", type: "register" },
        { name: "Trip Planner", desc: "Build personalized travel itineraries" },
        { name: "Visa Advisor", desc: "Guide on visa rules and documentation" },
        { name: "Hotel Recommender", desc: "Find hotels by budget and location" },
        { name: "Flight Tracker", desc: "Track flight times and delays" },
        { name: "Local Guide", desc: "Suggest attractions and restaurants" },
        { name: "Currency Converter", desc: "Convert currencies instantly" },
        { name: "Budget Estimator", desc: "Estimate total trip cost" },
        { name: "Weather Forecaster", desc: "Show live weather conditions" },
        { name: "Travel Insurance Advisor", desc: "Recommend insurance plans" },
      ],

      // ------------------ HUMAN RESOURCES ------------------
      "Human Resources": [
        { name: "Registration Agent", desc: "Register for AI HR Services", type: "register" },
        { name: "Resume Screener", desc: "Filter resumes automatically" },
        { name: "Interview Scheduler", desc: "Schedule candidate interviews" },
        { name: "Onboarding Assistant", desc: "Guide new employees" },
        { name: "Payroll Manager", desc: "Calculate salaries and bonuses" },
        { name: "Leave Tracker", desc: "Track leave balances" },
        { name: "Performance Reviewer", desc: "Evaluate employee metrics" },
        { name: "Recruitment Advisor", desc: "Suggest candidates for roles" },
        { name: "HR Policy Assistant", desc: "Explain HR policies" },
        { name: "Exit Interview Agent", desc: "Conduct digital exit surveys" },
      ],

      // ------------------ CYBERSECURITY ------------------
      Cybersecurity: [
        { name: "Registration Agent", desc: "Register for AI Cybersecurity Services", type: "register" },
        { name: "Threat Detector", desc: "Identify possible security breaches" },
        { name: "Phishing Analyzer", desc: "Detect phishing attempts" },
        { name: "Password Strength Checker", desc: "Rate password strength" },
        { name: "Malware Scanner", desc: "Scan for malicious files" },
        { name: "Network Monitor", desc: "Track unusual traffic activity" },
        { name: "Vulnerability Reporter", desc: "List potential software weaknesses" },
        { name: "Incident Responder", desc: "Provide emergency action plans" },
        { name: "Encryption Advisor", desc: "Recommend secure encryption methods" },
        { name: "Security Awareness Trainer", desc: "Educate employees on cyber safety" },
      ],

      // ------------------ MANUFACTURING ------------------
      Manufacturing: [
        { name: "Registration Agent", desc: "Register for AI Manufacturing Services", type: "register" },
        { name: "Production Optimizer", desc: "Enhance production line efficiency" },
        { name: "Predictive Maintenance", desc: "Predict equipment breakdowns" },
        { name: "Quality Inspector", desc: "Detect product defects" },
        { name: "Inventory Manager", desc: "Track raw material stock" },
        { name: "Supply Chain Planner", desc: "Plan logistics and material flow" },
        { name: "Cost Analyzer", desc: "Analyze and reduce manufacturing costs" },
        { name: "Safety Compliance Agent", desc: "Ensure factory safety standards" },
        { name: "Workflow Automator", desc: "Automate repetitive shop floor tasks" },
        { name: "Performance Dashboard Agent", desc: "Visualize production KPIs" },
      ],

      // ------------------ LEGAL & COMPLIANCE ------------------
      "Legal & Compliance": [
        { name: "Registration Agent", desc: "Register for Legal AI Services", type: "register" },
        { name: "Contract Summarizer", desc: "Summarize legal contracts" },
        { name: "Case Research Agent", desc: "Find similar past cases" },
        { name: "Document Validator", desc: "Check for missing legal clauses" },
        { name: "Policy Compliance Checker", desc: "Ensure adherence to policies" },
        { name: "Legal Chatbot", desc: "Answer basic law-related queries" },
        { name: "Risk Assessment Agent", desc: "Identify potential legal risks" },
        { name: "Regulation Monitor", desc: "Track new government laws" },
        { name: "E-Signature Verifier", desc: "Validate digital documents" },
        { name: "Legal Research Summarizer", desc: "Condense long case studies" },
      ],

      // ------------------ ENERGY & ENVIRONMENT ------------------
      "Energy & Environment": [
        { name: "Registration Agent", desc: "Register for Energy AI Services", type: "register" },
        { name: "Energy Consumption Tracker", desc: "Monitor daily energy usage" },
        { name: "Carbon Footprint Analyzer", desc: "Calculate carbon emissions" },
        { name: "Renewable Planner", desc: "Suggest solar/wind installation capacity" },
        { name: "Smart Grid Optimizer", desc: "Balance load in smart grids" },
        { name: "Emission Compliance Agent", desc: "Check environmental regulation compliance" },
        { name: "Recycling Advisor", desc: "Guide proper waste management" },
        { name: "Water Usage Tracker", desc: "Monitor water consumption" },
        { name: "Energy Forecast Agent", desc: "Predict future energy demand" },
        { name: "Sustainability Report Generator", desc: "Create green performance reports" },
      ],

      // ------------------ ENTERTAINMENT & MEDIA ------------------
      "Entertainment & Media": [
        { name: "Registration Agent", desc: "Register for AI Media Services", type: "register" },
        { name: "Content Creator", desc: "Generate video or blog ideas" },
        { name: "Trend Analyzer", desc: "Find trending topics online" },
        { name: "Script Writer", desc: "Create movie and show scripts" },
        { name: "Voiceover Generator", desc: "Generate synthetic voiceovers" },
        { name: "Video Editor Agent", desc: "Suggest video edits and effects" },
        { name: "Music Recommender", desc: "Suggest songs or soundtracks" },
        { name: "Social Media Scheduler", desc: "Plan and post social content" },
        { name: "Audience Sentiment Analyzer", desc: "Track audience reactions" },
        { name: "Creative Moodboard Agent", desc: "Generate design or content themes" },
      ],

      // ------------------ TRANSPORTATION & LOGISTICS ------------------
      "Transportation & Logistics": [
        { name: "Registration Agent", desc: "Register for AI Logistics Services", type: "register" },
        { name: "Route Optimizer", desc: "Find most efficient delivery routes" },
        { name: "Fleet Manager", desc: "Track vehicles in real time" },
        { name: "Fuel Efficiency Agent", desc: "Analyze fuel consumption" },
        { name: "Cargo Load Optimizer", desc: "Distribute cargo evenly" },
        { name: "Delivery Tracker", desc: "Track delivery schedules" },
        { name: "Traffic Forecaster", desc: "Predict traffic congestion" },
        { name: "Maintenance Scheduler", desc: "Schedule fleet maintenance" },
        { name: "Driver Safety Monitor", desc: "Analyze driver behavior" },
        { name: "Shipment Cost Estimator", desc: "Calculate shipping costs" },
      ],

      // ------------------ TELECOMMUNICATIONS ------------------
      "Telecommunications": [
        { name: "Registration Agent", desc: "Register for AI Telecom Services", type: "register" },
        { name: "Network Monitor", desc: "Monitor network performance" },
        { name: "Bandwidth Optimizer", desc: "Optimize bandwidth allocation" },
        { name: "Signal Analyzer", desc: "Analyze signal strength and quality" },
        { name: "Service Outage Predictor", desc: "Predict potential service disruptions" },
        { name: "Customer Support Bot", desc: "Handle technical support queries" },
        { name: "Usage Pattern Analyzer", desc: "Analyze user consumption patterns" },
        { name: "Infrastructure Planner", desc: "Plan network infrastructure" },
        { name: "Coverage Mapper", desc: "Map network coverage areas" },
        { name: "Spectrum Efficiency Agent", desc: "Optimize spectrum usage" },
      ],

      // ------------------ RESEARCH & DEVELOPMENT ------------------
      "Research & Development": [
        { name: "Registration Agent", desc: "Register for AI R&D Services", type: "register" },
        { name: "Literature Review Agent", desc: "Analyze research papers" },
        { name: "Data Analysis Assistant", desc: "Process research data" },
        { name: "Experiment Designer", desc: "Design research experiments" },
        { name: "Patent Analyzer", desc: "Search and analyze patents" },
        { name: "Research Collaborator Finder", desc: "Find potential collaborators" },
        { name: "Grant Writer", desc: "Assist in writing grant proposals" },
        { name: "Lab Equipment Monitor", desc: "Track lab equipment status" },
        { name: "Research Timeline Planner", desc: "Plan research milestones" },
        { name: "Publication Assistant", desc: "Format papers for publication" },
      ],

      // ------------------ SPORTS & ATHLETICS ------------------
      "Sports & Athletics": [
        { name: "Registration Agent", desc: "Register for AI Sports Services", type: "register" },
        { name: "Training Planner", desc: "Create personalized training plans" },
        { name: "Performance Analyzer", desc: "Analyze athletic performance" },
        { name: "Nutrition Advisor", desc: "Plan sports nutrition" },
        { name: "Injury Prevention Agent", desc: "Predict potential injuries" },
        { name: "Game Strategy Advisor", desc: "Analyze game tactics" },
        { name: "Recovery Monitor", desc: "Track recovery progress" },
        { name: "Team Analytics Agent", desc: "Analyze team performance" },
        { name: "Competition Scheduler", desc: "Plan competition schedule" },
        { name: "Equipment Advisor", desc: "Recommend sports equipment" },
      ],

      // ------------------ RETAIL ------------------
      "Retail": [
        { name: "Registration Agent", desc: "Register for AI Retail Services", type: "register" },
        { name: "Inventory Manager", desc: "Manage stock levels" },
        { name: "Sales Forecaster", desc: "Predict sales trends" },
        { name: "Price Optimizer", desc: "Optimize product pricing" },
        { name: "Customer Segmentation", desc: "Analyze customer groups" },
        { name: "Store Layout Planner", desc: "Optimize store layouts" },
        { name: "Promotion Analyzer", desc: "Track promotion effectiveness" },
        { name: "Staff Scheduler", desc: "Plan staff shifts" },
        { name: "Product Recommender", desc: "Suggest products to customers" },
        { name: "Shrinkage Prevention", desc: "Monitor inventory loss" },
      ],

      // ------------------ HOSPITALITY ------------------
      "Hospitality": [
        { name: "Registration Agent", desc: "Register for AI Hospitality Services", type: "register" },
        { name: "Guest Experience Manager", desc: "Monitor guest satisfaction" },
        { name: "Room Allocation Optimizer", desc: "Optimize room assignments" },
        { name: "Revenue Manager", desc: "Optimize pricing strategies" },
        { name: "Service Quality Monitor", desc: "Track service standards" },
        { name: "Event Planner", desc: "Plan and coordinate events" },
        { name: "Inventory Manager", desc: "Track hospitality supplies" },
        { name: "Staff Scheduler", desc: "Manage staff rotations" },
        { name: "Maintenance Coordinator", desc: "Schedule facility maintenance" },
        { name: "Guest Feedback Analyzer", desc: "Analyze guest reviews" },
      ],
    };

    return agents[domain] || [];
  },
};

angular.module('aiDashboardApp')
.constant('API_CONFIG', {
  // In production, point this to your Gateway (recommended).
  // For development, agents run on different ports.
  gateway: 'http://localhost:5050', // optional gateway
  agents: {
    health: 'http://localhost:5000/health',
    education: 'http://localhost:5001/education',
    finance: 'http://localhost:5002/finance'
  }
});
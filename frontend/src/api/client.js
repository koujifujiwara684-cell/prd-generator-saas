import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const prdAPI = {
  // Create a new PRD project
  createProject: async (title, description) => {
    const response = await api.post('/api/prd/projects', { title, description });
    return response.data;
  },

  // Generate PRD using multi-agent workflow
  generatePRD: async (projectId) => {
    const response = await api.post(`/api/prd/projects/${projectId}/generate`);
    return response.data;
  },

  // Get a project by ID
  getProject: async (projectId) => {
    const response = await api.get(`/api/prd/projects/${projectId}`);
    return response.data;
  },

  // List all projects
  listProjects: async (limit = 10, offset = 0) => {
    const response = await api.get('/api/prd/projects', { params: { limit, offset } });
    return response.data;
  },

  // Update a project
  updateProject: async (projectId, title, description) => {
    const response = await api.put(`/api/prd/projects/${projectId}`, { title, description });
    return response.data;
  },

  // Delete a project
  deleteProject: async (projectId) => {
    const response = await api.delete(`/api/prd/projects/${projectId}`);
    return response.data;
  },
};

export default api;

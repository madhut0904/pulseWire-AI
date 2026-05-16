import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const workflowService = {
  getAll: async () => {
    return api.get('/workflows');
  },
  getById: async (id) => {
    return api.get(`/workflow/${id}`);
  },
  trigger: async (data) => {
    return api.post('/webhook/news', data);
  }
};

export const articleService = {
  getAll: async () => {
    return api.get('/articles');
  },
};

export const logService = {
  getAll: async () => {
    return api.get('/posts');
  },
};

export default api;

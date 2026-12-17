const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:6543/api/v1';

export const categoryApi = {
  async getAll() {
    const response = await fetch(`${API_BASE_URL}/categories`);
    if (!response.ok) {
      throw new Error(`Failed to fetch categories (HTTP ${response.status})`);
    }
    return response.json();
  },
};
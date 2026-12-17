const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:6543/api/v1';

async function parseErrorMessage(response, fallback) {
  try {
    const errorData = await response.json();
    if (errorData && errorData.details) {
      return JSON.stringify(errorData.details);
    }
  } catch {
    // Fallback when server returns non-JSON error (e.g. HTML 500)
  }
  return `${fallback} (HTTP ${response.status})`;
}

export const productApi = {
  async getAll() {
    const response = await fetch(`${API_BASE_URL}/products`);
    if (!response.ok) {
      throw new Error(`Failed to fetch products (HTTP ${response.status})`);
    }
    return response.json();
  },

  async getById(id) {
    const response = await fetch(`${API_BASE_URL}/products/${id}`);
    if (!response.ok) {
      throw new Error(`Failed to fetch product with id ${id} (HTTP ${response.status})`);
    }
    return response.json();
  },

  async create(product) {
    const response = await fetch(`${API_BASE_URL}/products`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(product),
    });

    if (!response.ok) {
      throw new Error(await parseErrorMessage(response, 'Failed to create product'));
    }
    return response.json();
  },

  async update(id, productUpdate) {
    const response = await fetch(`${API_BASE_URL}/products/${id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(productUpdate),
    });

    if (!response.ok) {
      throw new Error(await parseErrorMessage(response, 'Failed to update product'));
    }
    return response.json();
  },

  async delete(id) {
    const response = await fetch(`${API_BASE_URL}/products/${id}`, {
      method: 'DELETE',
    });

    if (!response.ok) {
      throw new Error(`Failed to delete product with id ${id} (HTTP ${response.status})`);
    }
  },
};

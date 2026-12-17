import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { productApi } from '../api/productApi';
import { categoryApi } from '../api/categoryApi';

const ProductFormPage = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const isEditMode = Boolean(id);

  const [formData, setFormData] = useState({
    name: '',
    description: '',
    price: '',
    stock: '',
    category_id: '',
  });

  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(isEditMode);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState(null);
  const [validationErrors, setValidationErrors] = useState({});

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const data = await categoryApi.getAll();
        setCategories(data);
      } catch (err) {
        // Non-blocking: form tetap bisa dipakai jika user tahu category_id
      }
    };
    fetchCategories();
  }, []);

  useEffect(() => {
    const fetchProduct = async () => {
      if (!isEditMode || !id) return;
      try {
        const product = await productApi.getById(parseInt(id, 10));
        setFormData({
          name: product.name,
          description: product.description || '',
          price: String(product.price),
          stock: String(product.stock),
          category_id: String(product.category_id),
        });
        setLoading(false);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load product');
        setLoading(false);
      }
    };

    fetchProduct();
  }, [id, isEditMode]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));

    if (validationErrors[name]) {
      setValidationErrors((prev) => ({
        ...prev,
        [name]: '',
      }));
    }
  };

  const validate = () => {
    const errors = {};
    const numericPrice = parseFloat(formData.price);
    const numericStock = parseInt(formData.stock, 10);
    const numericCategory = parseInt(formData.category_id, 10);

    if (!formData.name) errors.name = 'Name is required';
    if (formData.name && formData.name.length < 1) {
      errors.name = 'Name must not be empty';
    }
    if (formData.name && formData.name.length > 150) {
      errors.name = 'Name must be at most 150 characters';
    }
    if (Number.isNaN(numericPrice) || numericPrice <= 0) {
      errors.price = 'Price must be greater than 0';
    }
    if (Number.isNaN(numericStock) || numericStock < 0) {
      errors.stock = 'Stock must be 0 or more';
    }
    if (Number.isNaN(numericCategory) || numericCategory < 1) {
      errors.category_id = 'Category is required';
    }
    if (formData.description && formData.description.length > 500) {
      errors.description = 'Description must be at most 500 characters';
    }

    setValidationErrors(errors);
    return Object.keys(errors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!validate()) return;

    setSubmitting(true);
    setError(null);

    try {
      const payload = {
        ...formData,
        price: parseFloat(formData.price),
        stock: parseInt(formData.stock, 10),
        category_id: parseInt(formData.category_id, 10),
      };
      if (isEditMode) {
        await productApi.update(parseInt(id, 10), payload);
      } else {
        await productApi.create(payload);
      }
      navigate('/products');
    } catch (err) {
      let errorMessage = 'An error occurred';
      if (err instanceof Error) {
        try {
          const parsedErrors = JSON.parse(err.message);
          if (typeof parsedErrors === 'object' && parsedErrors !== null) {
            const formattedErrors = Object.entries(parsedErrors).reduce(
              (acc, [key, messages]) => {
                acc[key] = Array.isArray(messages) ? messages[0] : messages;
                return acc;
              },
              {}
            );
            setValidationErrors(formattedErrors);
            errorMessage = 'Please fix the validation errors';
          } else {
            errorMessage = err.message;
          }
        } catch {
          errorMessage = err.message;
        }
      }
      setError(errorMessage);
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) return <div className="text-center p-4">Loading...</div>;

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">
        {isEditMode ? 'Edit' : 'Create'} Product
      </h1>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="bg-white shadow-md rounded-lg p-6">
        <div className="mb-4">
          <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="name">
            Name*
          </label>
          <input
            id="name"
            name="name"
            type="text"
            value={formData.name}
            onChange={handleChange}
            className={`shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none ${
              validationErrors.name ? 'border-red-500' : ''
            }`}
          />
          {validationErrors.name && (
            <p className="text-red-500 text-xs italic mt-1">{validationErrors.name}</p>
          )}
        </div>

        <div className="mb-4">
          <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="description">
            Description
          </label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={3}
            className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none"
          />
          {validationErrors.description && (
            <p className="text-red-500 text-xs italic mt-1">{validationErrors.description}</p>
          )}
        </div>

        <div className="mb-4">
          <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="price">
            Price*
          </label>
          <input
            id="price"
            name="price"
            type="number"
            step="0.01"
            min="0.01"
            value={formData.price}
            onChange={handleChange}
            className={`shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none ${
              validationErrors.price ? 'border-red-500' : ''
            }`}
          />
          {validationErrors.price && (
            <p className="text-red-500 text-xs italic mt-1">{validationErrors.price}</p>
          )}
        </div>

        <div className="mb-4">
          <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="stock">
            Stock*
          </label>
          <input
            id="stock"
            name="stock"
            type="number"
            min="0"
            step="1"
            value={formData.stock}
            onChange={handleChange}
            className={`shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none ${
              validationErrors.stock ? 'border-red-500' : ''
            }`}
          />
          {validationErrors.stock && (
            <p className="text-red-500 text-xs italic mt-1">{validationErrors.stock}</p>
          )}
        </div>

        <div className="mb-6">
          <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="category_id">
            Category*
          </label>
          <select
            id="category_id"
            name="category_id"
            value={formData.category_id}
            onChange={handleChange}
            className={`shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none ${
              validationErrors.category_id ? 'border-red-500' : ''
            }`}
          >
            <option value="">Select a category</option>
            {categories.map((cat) => (
              <option key={cat.id} value={cat.id}>
                {cat.name}
              </option>
            ))}
          </select>
          {validationErrors.category_id && (
            <p className="text-red-500 text-xs italic mt-1">{validationErrors.category_id}</p>
          )}
        </div>

        <div className="flex items-center justify-between">
          <button
            type="submit"
            disabled={submitting}
            className={`bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded ${
              submitting ? 'opacity-50 cursor-not-allowed' : ''
            }`}
          >
            {submitting ? 'Saving...' : isEditMode ? 'Update' : 'Create'}
          </button>
          <button
            type="button"
            onClick={() => navigate('/products')}
            className="bg-gray-300 hover:bg-gray-400 text-gray-800 font-bold py-2 px-4 rounded"
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
};

export default ProductFormPage;
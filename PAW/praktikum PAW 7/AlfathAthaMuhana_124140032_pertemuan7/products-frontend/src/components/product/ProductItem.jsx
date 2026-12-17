import React from 'react';
import { Link } from 'react-router-dom';

const ProductItem = ({ product, onDelete }) => {
  return (
    <tr>
      <td className="py-4 px-4">
        <Link
          to={`/products/${product.id}`}
          className="text-blue-600 hover:text-blue-800 font-medium"
        >
          {product.name}
        </Link>
      </td>
      <td className="py-4 px-4">${Number(product.price).toFixed(2)}</td>
      <td className="py-4 px-4">{product.stock}</td>
      <td className="py-4 px-4">Category #{product.category_id}</td>
      <td className="py-4 px-4">
        <span
          className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
            product.stock > 0
              ? 'bg-green-100 text-green-800'
              : 'bg-red-100 text-red-800'
          }`}
        >
          {product.stock > 0 ? 'In Stock' : 'Out of Stock'}
        </span>
      </td>
      <td className="py-4 px-4 text-right space-x-2">
        <Link
          to={`/products/${product.id}/edit`}
          className="text-blue-600 hover:text-blue-800"
        >
          Edit
        </Link>
        <button
          onClick={onDelete}
          className="text-red-600 hover:text-red-800"
        >
          Delete
        </button>
      </td>
    </tr>
  );
};

export default ProductItem;
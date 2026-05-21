import { useState, useEffect } from 'react';
import { Pencil, Trash2, Plus, RefreshCw } from 'lucide-react';

const MENU_API = 'http://localhost:8081/api/v1/menus';

export default function MenuComponent() {
  const [menus, setMenus] = useState([]);
  const [loading, setLoading] = useState(true);
  const [isModalOpen, setIsModalOpen] = useState(false);
  
  // Form State
  const [formData, setFormData] = useState({ id: '', name: '', description: '', price: 0, category_id: '', availability_status: 'available' });
  const [isEditing, setIsEditing] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    fetchMenus();
  }, []);

  const fetchMenus = async () => {
    try {
      setLoading(true);
      const res = await fetch(MENU_API);
      if (res.ok) {
        const data = await res.json();
        setMenus(data || []);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!confirm('Are you sure you want to delete this menu item?')) return;
    try {
      await fetch(`${MENU_API}/${id}`, { method: 'DELETE' });
      fetchMenus();
    } catch (e) {
      console.error(e);
    }
  };

  const openAddModal = () => {
    setFormData({ id: '', name: '', description: '', price: 0, category_id: '', availability_status: 'available' });
    setIsEditing(false);
    setIsModalOpen(true);
  };

  const openEditModal = (menu) => {
    setFormData(menu);
    setIsEditing(true);
    setIsModalOpen(true);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      if (isEditing) {
        await fetch(`${MENU_API}/${formData.id}`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
             ...formData,
             price: parseFloat(formData.price)
          }),
        });
      } else {
        await fetch(MENU_API, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            ...formData,
             price: parseFloat(formData.price)
          }),
        });
      }
      setIsModalOpen(false);
      fetchMenus();
    } catch (e) {
      console.error(e);
      alert('Failed to save menu');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div>
      <div className="header">
        <div>
          <h1>Menu Items</h1>
          <p style={{ color: 'var(--text-muted)' }}>Manage dishes, prices, and dynamically update AI embeddings.</p>
        </div>
        <button className="btn-primary" style={{ display: 'flex', alignItems: 'center', gap: '8px' }} onClick={openAddModal}>
          <Plus size={18} /> Add Menu Item
        </button>
      </div>

      <div className="glass table-container">
        {loading ? (
          <div style={{ padding: '40px', textAlign: 'center', color: 'var(--text-muted)' }}>
             <RefreshCw className="spin" size={24} /> Loading menu catalog...
          </div>
        ) : (
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Description</th>
                <th>Category</th>
                <th>Price</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {menus.map(menu => (
                <tr key={menu.id}>
                  <td>{menu.id}</td>
                  <td style={{ fontWeight: 500 }}>{menu.name}</td>
                  <td style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>{menu.description}</td>
                  <td><span className="badge">{menu.category_id}</span></td>
                  <td>${menu.price?.toFixed(2)}</td>
                  <td>{menu.availability_status}</td>
                  <td>
                    <div style={{ display: 'flex', gap: '4px' }}>
                      <button className="btn-icon" onClick={() => openEditModal(menu)}><Pencil size={16} /></button>
                      <button className="btn-icon" style={{ color: 'var(--danger)' }} onClick={() => handleDelete(menu.id)}><Trash2 size={16} /></button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>

      {isModalOpen && (
        <div className="modal-overlay">
          <div className="glass modal-content">
            <h2>{isEditing ? 'Edit Menu Item' : 'New Menu Item'}</h2>
            <form onSubmit={handleSubmit}>
              {!isEditing && (
                <div className="form-group">
                  <label>ID</label>
                  <input required value={formData.id} onChange={e => setFormData({...formData, id: e.target.value})} placeholder="e.g. 1" />
                </div>
              )}
              <div className="form-group">
                <label>Name</label>
                <input required value={formData.name} onChange={e => setFormData({...formData, name: e.target.value})} placeholder="e.g. Spicy Basil Chicken" />
              </div>
              <div className="form-group">
                <label>Description</label>
                <textarea required rows={3} value={formData.description} onChange={e => setFormData({...formData, description: e.target.value})} placeholder="Dish details..." />
              </div>
              <div className="form-group">
                <label>Category</label>
                <input required value={formData.category_id} onChange={e => setFormData({...formData, category_id: e.target.value})} placeholder="e.g. main-course" />
              </div>
              <div className="form-group">
                <label>Price ($)</label>
                <input type="number" step="0.01" required value={formData.price} onChange={e => setFormData({...formData, price: e.target.value})} />
              </div>
              <div className="form-group">
                <label>Availability</label>
                <select value={formData.availability_status} onChange={e => setFormData({...formData, availability_status: e.target.value})}>
                  <option value="available">Available</option>
                  <option value="out_of_stock">Out of Stock</option>
                </select>
              </div>
              <div className="flex-gap">
                <button type="button" onClick={() => setIsModalOpen(false)} style={{ background: 'transparent', color: 'var(--text-muted)' }}>Cancel</button>
                <button type="submit" className="btn-primary" disabled={submitting}>
                  {submitting ? 'Updating AI Embedding...' : 'Save & Generate Embedding'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

import { useState, useEffect } from 'react';
import { Pencil, Trash2, Plus, RefreshCw, UserCheck } from 'lucide-react';

const USER_API = 'http://localhost:8082/api/v1/users';

export default function UserComponent() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [isModalOpen, setIsModalOpen] = useState(false);
  
  // Form State
  const [formData, setFormData] = useState({ id: '', name: '', dietary_preferences: '' });
  const [isEditing, setIsEditing] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      setLoading(true);
      const res = await fetch(USER_API);
      if (res.ok) {
        const data = await res.json();
        setUsers(data || []);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!confirm('Are you sure you want to delete this user profile?')) return;
    try {
      await fetch(`${USER_API}/${id}`, { method: 'DELETE' });
      fetchUsers();
    } catch (e) {
      console.error(e);
    }
  };

  const openAddModal = () => {
    setFormData({ id: '', name: '', dietary_preferences: '' });
    setIsEditing(false);
    setIsModalOpen(true);
  };

  const openEditModal = (user) => {
    setFormData({
      ...user,
      dietary_preferences: Array.isArray(user.dietary_preferences) 
        ? user.dietary_preferences.join(', ') 
        : (user.dietary_preferences || '')
    });
    setIsEditing(true);
    setIsModalOpen(true);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    
    // Convert comma-separated string to array for backend
    const dietaryArray = formData.dietary_preferences
      ? formData.dietary_preferences.split(',').map(s => s.trim()).filter(s => s !== '')
      : [];

    try {
      // POST is an upsert in the user-service
      await fetch(USER_API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...formData,
          dietary_preferences: dietaryArray
        }),
      });
      setIsModalOpen(false);
      fetchUsers();
    } catch (e) {
      console.error(e);
      alert('Failed to save user');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div>
      <div className="header">
        <div>
          <h1>User Management</h1>
          <p style={{ color: 'var(--text-muted)' }}>Manage user profiles and update dietary preferences.</p>
        </div>
        <button className="btn-primary" style={{ display: 'flex', alignItems: 'center', gap: '8px' }} onClick={openAddModal}>
          <Plus size={18} /> Add User
        </button>
      </div>

      <div className="glass table-container">
        {loading ? (
          <div style={{ padding: '40px', textAlign: 'center', color: 'var(--text-muted)' }}>
             <RefreshCw className="spin" size={24} /> Loading users...
          </div>
        ) : users.length === 0 ? (
           <div style={{ padding: '40px', textAlign: 'center', color: 'var(--text-muted)' }}>
             No user profiles found.
           </div>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Profile ID</th>
                <th>Name</th>
                <th>Dietary Preferences</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {users.map(user => (
                <tr key={user.id}>
                  <td>
                    <div style={{ display: 'flex', gap: '8px', alignItems: 'center'}}>
                      <UserCheck size={16} color="var(--primary)"/> {user.id}
                    </div>
                  </td>
                  <td style={{ fontWeight: 500 }}>{user.name}</td>
                  <td>
                    {Array.isArray(user.dietary_preferences) && user.dietary_preferences.length > 0 ? (
                      <div style={{ display: 'flex', gap: '4px', flexWrap: 'wrap' }}>
                        {user.dietary_preferences.map(pref => (
                          <span key={pref} className="badge">{pref}</span>
                        ))}
                      </div>
                    ) : (
                      <span style={{ color: 'var(--text-muted)', fontStyle: 'italic'}}>None specified</span>
                    )}
                  </td>
                  <td>
                    <div style={{ display: 'flex', gap: '4px' }}>
                      <button className="btn-icon" onClick={() => openEditModal(user)}><Pencil size={16} /></button>
                      <button className="btn-icon" style={{ color: 'var(--danger)' }} onClick={() => handleDelete(user.id)}><Trash2 size={16} /></button>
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
            <h2>{isEditing ? 'Edit User Profile' : 'New User Profile'}</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label>Profile ID</label>
                <input required disabled={isEditing} value={formData.id} onChange={e => setFormData({...formData, id: e.target.value})} placeholder="e.g. user123" />
              </div>
              <div className="form-group">
                <label>Name</label>
                <input required value={formData.name} onChange={e => setFormData({...formData, name: e.target.value})} placeholder="e.g. John Doe" />
              </div>
              <div className="form-group">
                <label>Dietary Preferences</label>
                <input value={formData.dietary_preferences} onChange={e => setFormData({...formData, dietary_preferences: e.target.value})} placeholder="e.g. vegan, nut-free" />
                <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginTop: '4px' }}>Comma separated values used for menu matching.</p>
              </div>
              
              <div className="flex-gap">
                <button type="button" onClick={() => setIsModalOpen(false)} style={{ background: 'transparent', color: 'var(--text-muted)' }}>Cancel</button>
                <button type="submit" className="btn-primary" disabled={submitting}>
                  {submitting ? 'Saving...' : 'Save Profile'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

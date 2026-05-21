import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Utensils, Users, Send, Bot, CheckCircle } from 'lucide-react';

const MENU_API = 'http://localhost:8081/api/v1/menus';
const USER_API = 'http://localhost:8082/api/v1/users';
const REC_API = 'http://localhost:8000/api/v1/recommendations';

export default function Dashboard() {
  const [users, setUsers] = useState([]);
  const [menus, setMenus] = useState([]);
  const [selectedUserId, setSelectedUserId] = useState('');
  
  // Chat state
  const [query, setQuery] = useState('');
  const [loadingChat, setLoadingChat] = useState(false);
  const [chatResponse, setChatResponse] = useState(null);
  
  // Menu selection
  const [selectedMenuId, setSelectedMenuId] = useState(null);

  useEffect(() => {
    // Fetch users for the dropdown
    fetch(USER_API)
      .then(res => res.json())
      .then(data => {
        if (data && data.length > 0) {
          setUsers(data);
          setSelectedUserId(data[0].id);
        }
      })
      .catch(err => console.error(err));

    // Fetch menus for the selector grid
    fetch(MENU_API)
      .then(res => res.json())
      .then(data => setMenus(data || []))
      .catch(err => console.error(err));
  }, []);

  const handleSendQuery = async (e) => {
    e.preventDefault();
    if (!query.trim() || !selectedUserId) return;
    
    setLoadingChat(true);
    setChatResponse(null);

    try {
      const res = await fetch(REC_API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: selectedUserId,
          query: query
        })
      });
      const data = await res.json();
      setChatResponse(data);
    } catch (err) {
      console.error(err);
      setChatResponse({ recommendation: "Failed to connect to recommendation service." });
    } finally {
      setLoadingChat(false);
    }
  };

  return (
    <div>
      <h1>Welcome to Smart Menu Admin</h1>
      <p style={{ color: 'var(--text-muted)' }}>Use the sidebar to navigate the platform, or try the AI Recommender below.</p>
      
      {/* Action Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '24px', marginTop: '24px', marginBottom: '40px' }}>
         <div className="glass" style={{ padding: '24px', textAlign: 'center' }}>
            <Utensils size={32} color="var(--primary)" style={{ marginBottom: '12px' }}/>
            <h2>Menu Management</h2>
            <Link to="/menus"><button className="btn-primary">Manage Menus</button></Link>
         </div>

         <div className="glass" style={{ padding: '24px', textAlign: 'center' }}>
            <Users size={32} color="#8b5cf6" style={{ marginBottom: '12px' }}/>
            <h2>User Management</h2>
            <Link to="/users"><button className="btn-primary" style={{ background: '#8b5cf6' }}>Manage Users</button></Link>
         </div>
      </div>

      {/* Chat Section */}
      <div className="glass" style={{ padding: '32px', marginBottom: '40px' }}>
        <h2 style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
           <Bot color="var(--primary)" /> Ask the AI Chef
        </h2>
        <form onSubmit={handleSendQuery} style={{ display: 'flex', gap: '16px', alignItems: 'flex-end', marginBottom: '24px' }}>
           <div className="form-group" style={{ margin: 0, minWidth: '150px' }}>
             <label>Select User Context</label>
             <select value={selectedUserId} onChange={e => setSelectedUserId(e.target.value)}>
               {users.map(u => (
                 <option key={u.id} value={u.id}>
                   {u.name} ({Array.isArray(u.dietary_preferences) && u.dietary_preferences.length > 0 ? u.dietary_preferences.join(', ') : 'No Dietary Prefs'})
                 </option>
               ))}
               {users.length === 0 && <option value="">No Users mapped</option>}
             </select>
           </div>
           
           <div className="form-group" style={{ margin: 0, flex: 1 }}>
             <label>Food Query</label>
             <input 
               value={query} 
               onChange={e => setQuery(e.target.value)} 
               placeholder="e.g. I want something spicy and dairy-free..." 
             />
           </div>

           <button type="submit" className="btn-primary" disabled={loadingChat || !selectedUserId} style={{ height: '42px', padding: '0 24px', display: 'flex', alignItems: 'center', gap: '8px' }}>
             {loadingChat ? 'Thinking...' : <><Send size={16}/> Ask</>}
           </button>
        </form>

        {chatResponse && (
          <div style={{ background: 'rgba(59, 130, 246, 0.1)', border: '1px solid var(--primary)', borderRadius: '12px', padding: '24px' }}>
            <h3 style={{ margin: '0 0 12px 0', fontSize: '1rem', color: 'var(--primary)' }}>AI Recommendation</h3>
            <p style={{ margin: 0, lineHeight: 1.6 }}>{chatResponse.recommendation}</p>
            {chatResponse.applied_dietary_profile && (
              <div style={{ marginTop: '12px', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                Applied Profile: {chatResponse.applied_dietary_profile.join(', ')}
              </div>
            )}
          </div>
        )}
      </div>

      {/* Menu Selection Section */}
      <h2>Available Menus</h2>
      <p style={{ color: 'var(--text-muted)', marginBottom: '24px' }}>Select an item based on the AI's recommendation.</p>
      
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '20px' }}>
        {menus.map(menu => {
          const isSelected = selectedMenuId === menu.id;
          return (
            <div 
              key={menu.id} 
              className="glass" 
              onClick={() => setSelectedMenuId(menu.id)}
              style={{ 
                padding: '24px', 
                cursor: 'pointer', 
                border: isSelected ? '2px solid var(--primary)' : '1px solid var(--border)',
                transform: isSelected ? 'scale(1.02)' : 'none',
                transition: 'all 0.2s',
                position: 'relative'
              }}
            >
              {isSelected && (
                <div style={{ position: 'absolute', top: '16px', right: '16px', color: 'var(--primary)' }}>
                   <CheckCircle size={24} />
                </div>
              )}
              <h3 style={{ margin: '0 0 8px 0', fontSize: '1.25rem' }}>{menu.name}</h3>
              <p style={{ margin: '0 0 16px 0', fontSize: '0.875rem', color: 'var(--text-muted)' }}>
                 {menu.description}
              </p>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <span className="badge">{menu.category_id}</span>
                <span style={{ fontWeight: 'bold' }}>${menu.price.toFixed(2)}</span>
              </div>
            </div>
          );
        })}
        {menus.length === 0 && <p style={{ color: 'var(--text-muted)' }}>No menus found.</p>}
      </div>

    </div>
  );
}

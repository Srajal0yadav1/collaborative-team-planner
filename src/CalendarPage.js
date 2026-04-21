import React, { useState, useEffect, useCallback } from 'react';
import { Calendar, momentLocalizer } from 'react-big-calendar';
import moment from 'moment';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import 'react-big-calendar/lib/css/react-big-calendar.css';

const localizer = momentLocalizer(moment);

const formatDateForInput = (date) => {
  if (!date) return '';
  return moment(date).format('YYYY-MM-DDTHH:mm');
};

function CalendarPage() {
  const [events, setEvents] = useState([]);
  const [currentUser, setCurrentUser] = useState({ username: "", role: "" });
  const navigate = useNavigate();

  // Navigation State
  const [date, setDate] = useState(new Date());
  const [view, setView] = useState('month');

  // Modal State
  const [showFormModal, setShowFormModal] = useState(false);
  const [showDetailsModal, setShowDetailsModal] = useState(false);
  
  // Form & Details State
  const [isEditing, setIsEditing] = useState(false);
  const [formData, setFormData] = useState({ id: null, title: "", start: "", end: "", description: "" });
  const [selectedEvent, setSelectedEvent] = useState(null);

  useEffect(() => {
    const token = sessionStorage.getItem('access_token');
    const username = sessionStorage.getItem('username');
    const role = sessionStorage.getItem('user_role');

    if (!token) {
      navigate('/');
      return;
    }
    setCurrentUser({ username, role });
    fetchEvents(token);
  }, [navigate]);

  const fetchEvents = async (token) => {
    try {
      const response = await axios.get('http://127.0.0.1:8000/events/', {
        headers: { Authorization: `Bearer ${token}` }
      });
      
      const formattedEvents = response.data.map(event => ({
        id: event.EventID,
        title: event.EventTitle,
        start: new Date(event.StartDateTime),
        end: new Date(event.EndDateTime),
        description: event.EventDescription,
        
        // --- AUDIT INFO ---
        createdBy: event.CreatedBy,
        creatorName: event.CreatorName,
        modifierName: event.ModifierName,      // <--- NEW
        lastModifiedDate: event.LastModifiedDate, // <--- NEW
        
        allDay: false
      }));
      setEvents(formattedEvents);
    } catch (error) {
      console.error("Error fetching events:", error);
    }
  };

  const onNavigate = useCallback((newDate) => setDate(newDate), [setDate]);
  const onView = useCallback((newView) => setView(newView), [setView]);

  const handleOpenCreate = (slotInfo) => {
    setIsEditing(false);
    const start = slotInfo ? slotInfo.start : new Date();
    const end = slotInfo ? slotInfo.end : moment(new Date()).add(1, 'hour').toDate();

    setFormData({
      id: null,
      title: "",
      start: formatDateForInput(start),
      end: formatDateForInput(end),
      description: ""
    });
    
    setShowDetailsModal(false); 
    setShowFormModal(true);
  };

  const handleSelectEvent = (event) => {
    setSelectedEvent(event);
    setShowDetailsModal(true);
  };

  const handleOpenEdit = () => {
    setIsEditing(true);
    setFormData({
      id: selectedEvent.id,
      title: selectedEvent.title,
      start: formatDateForInput(selectedEvent.start),
      end: formatDateForInput(selectedEvent.end),
      description: selectedEvent.description || ""
    });
    setShowDetailsModal(false); 
    setShowFormModal(true);     
  };

  const handleSave = async () => {
    if (!formData.title || !formData.start || !formData.end) {
      alert("Title and Dates are required");
      return;
    }

    const token = sessionStorage.getItem('access_token');
    const payload = {
      title: formData.title,
      start: formData.start,
      end: formData.end,
      description: formData.description
    };

    try {
      if (isEditing) {
        await axios.put(`http://127.0.0.1:8000/events/${formData.id}`, payload, {
          headers: { Authorization: `Bearer ${token}` }
        });
        alert("Event Updated!");
      } else {
        await axios.post('http://127.0.0.1:8000/events/', payload, {
          headers: { Authorization: `Bearer ${token}` }
        });
        alert("Event Created!");
      }

      setShowFormModal(false);
      fetchEvents(token);
    } catch (error) {
      console.error("Save error:", error);
      alert("Failed to save event.");
    }
  };

  const handleDelete = async () => {
    if (!window.confirm("Delete this event?")) return;
    
    const token = sessionStorage.getItem('access_token');
    try {
      await axios.delete(`http://127.0.0.1:8000/events/${selectedEvent.id}`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      alert("Event Deleted!");
      setShowDetailsModal(false);
      fetchEvents(token);
    } catch (error) {
      alert("Failed to delete.");
    }
  };

  const handleLogout = () => {
    sessionStorage.clear();
    navigate('/');
  };

  const modalOverlay = {
    position: 'fixed', top: 0, left: 0, right: 0, bottom: 0,
    backgroundColor: 'rgba(0,0,0,0.6)', display: 'flex', justifyContent: 'center', alignItems: 'center', zIndex: 1000
  };
  const modalBox = {
    backgroundColor: 'white', padding: '25px', borderRadius: '10px', width: '450px', boxShadow: '0 5px 15px rgba(0,0,0,0.3)', position: 'relative'
  };
  const labelStyle = { display: 'block', marginBottom: '5px', fontWeight: 'bold', fontSize: '14px' };
  const inputStyle = { width: '100%', padding: '10px', marginBottom: '15px', border: '1px solid #ccc', borderRadius: '5px' };

  return (
    <div style={{ height: '100vh', display: 'flex', flexDirection: 'column' }}>
      <div style={{ padding: '15px 30px', backgroundColor: '#282c34', color: 'white', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '20px' }}>
          <h2 style={{ margin: 0 }}>📅 Team Planner</h2>
          <button onClick={() => handleOpenCreate(null)} style={{ padding: '8px 16px', backgroundColor: '#28a745', color: 'white', border: 'none', borderRadius: '5px', cursor: 'pointer', fontWeight: 'bold' }}>
            + New Event
          </button>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '20px' }}>
          <span>Hello, <b>{currentUser.username}</b> ({currentUser.role})</span>
          <button onClick={handleLogout} style={{ padding: '6px 12px', backgroundColor: '#d9534f', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>Logout</button>
        </div>
      </div>

      <div style={{ padding: '20px', flex: 1, backgroundColor: '#f4f4f9' }}>
        <div style={{ backgroundColor: 'white', padding: '20px', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.1)', height: '85vh' }}>
          <Calendar
            localizer={localizer}
            events={events}
            startAccessor="start"
            endAccessor="end"
            selectable={true}
            onSelectSlot={handleOpenCreate}
            onSelectEvent={handleSelectEvent}
            date={date}
            onNavigate={onNavigate}
            view={view}
            onView={onView}
            views={['month', 'week', 'day', 'agenda']}
            style={{ height: '100%' }}
          />
        </div>
      </div>

      {showFormModal && (
        <div style={modalOverlay}>
          <div style={modalBox}>
            <h3 style={{ marginTop: 0 }}>{isEditing ? "Edit Event" : "Add New Event"}</h3>
            <label style={labelStyle}>Title</label>
            <input type="text" value={formData.title} onChange={(e) => setFormData({...formData, title: e.target.value})} style={inputStyle} />
            <label style={labelStyle}>Start Date & Time</label>
            <input type="datetime-local" value={formData.start} onChange={(e) => setFormData({...formData, start: e.target.value})} style={inputStyle} />
            <label style={labelStyle}>End Date & Time</label>
            <input type="datetime-local" value={formData.end} onChange={(e) => setFormData({...formData, end: e.target.value})} style={inputStyle} />
            <label style={labelStyle}>Description</label>
            <textarea value={formData.description} onChange={(e) => setFormData({...formData, description: e.target.value})} style={{...inputStyle, height: '80px'}} />
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '10px' }}>
              <button onClick={() => setShowFormModal(false)} style={{ padding: '10px 20px', cursor: 'pointer', border: 'none', background: '#ccc', borderRadius: '5px' }}>Cancel</button>
              <button onClick={handleSave} style={{ padding: '10px 20px', cursor: 'pointer', border: 'none', background: '#007bff', color: 'white', borderRadius: '5px' }}>{isEditing ? "Update Event" : "Create Event"}</button>
            </div>
          </div>
        </div>
      )}

      {showDetailsModal && selectedEvent && (
        <div style={modalOverlay}>
          <div style={modalBox}>
            <h3 style={{ marginTop: 0, color: '#007bff' }}>{selectedEvent.title}</h3>
            
            <p><strong>🕒 Start:</strong> {moment(selectedEvent.start).format('LLL')}</p>
            <p><strong>🏁 End:</strong> {moment(selectedEvent.end).format('LLL')}</p>
            <p><strong>👤 Created By:</strong> {selectedEvent.creatorName || "Unknown"}</p>
            
            {/* --- NEW AUDIT LINE --- */}
            {selectedEvent.modifierName && (
               <p style={{ color: '#d35400', fontSize: '0.9rem', fontStyle: 'italic' }}>
                  <strong>⚠️ Last Edited By:</strong> {selectedEvent.modifierName} on {moment(selectedEvent.lastModifiedDate).format('LLL')}
               </p>
            )}

            <p><strong>📝 Description:</strong></p>
            <div style={{ background: '#f9f9f9', padding: '10px', borderRadius: '5px', marginBottom: '20px' }}>
              {selectedEvent.description || "No description provided."}
            </div>
            
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <button onClick={() => handleOpenCreate(null)} style={{ padding: '8px 15px', backgroundColor: '#28a745', color: 'white', border: 'none', borderRadius: '5px', cursor: 'pointer', fontWeight: 'bold' }}>+ New</button>
              <button onClick={() => setShowDetailsModal(false)} style={{ padding: '8px 15px', cursor: 'pointer' }}>Close</button>
              <button onClick={handleOpenEdit} style={{ padding: '8px 15px', backgroundColor: '#ffc107', border: 'none', borderRadius: '5px', cursor: 'pointer', fontWeight: 'bold' }}>Edit</button>
              <button onClick={handleDelete} style={{ padding: '8px 15px', backgroundColor: '#dc3545', color: 'white', border: 'none', borderRadius: '5px', cursor: 'pointer' }}>Delete</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default CalendarPage;
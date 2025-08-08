# 💰 Payout Management System

A complete full-stack application for managing payouts with a modern web interface.

## 📁 Project Structure

```
payout_application/
├── backend/                 # Flask API server
│   ├── app.py              # Main Flask application
│   └── requirements.txt    # Python dependencies
├── frontend/               # Web interface
│   ├── index.html         # Main HTML page
│   ├── styles.css         # CSS styling
│   └── script.js          # JavaScript functionality
├── start_backend.bat      # Backend startup script
├── start_frontend.bat     # Frontend startup script
└── README.md             # This file
```

## 🚀 Quick Start

### Method 1: Using Batch Scripts (Recommended)

1. **Start the Backend Server:**
   - Double-click `start_backend.bat`
   - Backend will run on http://localhost:5000

2. **Start the Frontend Server:**
   - Double-click `start_frontend.bat`
   - Frontend will run on http://localhost:8000

### Method 2: Manual Start

1. **Start Backend:**
   ```powershell
   cd backend
   pip install -r requirements.txt
   python app.py
   ```

2. **Start Frontend (in a new terminal):**
   ```powershell
   cd frontend
   python -m http.server 8000
   ```

## 🌟 Features

### Backend API (Flask)
- ✅ Create new payouts
- ✅ Retrieve all payouts
- ✅ Get specific payout by ID
- ✅ Update payout status
- ✅ Delete payouts
- ✅ CORS enabled for frontend communication
- ✅ SQLite database with automatic initialization
- ✅ Input validation and error handling

### Frontend (HTML/CSS/JavaScript)
- ✅ Modern, responsive design
- ✅ Create payouts with validation
- ✅ View all payouts in a card layout
- ✅ Update payout status via modal dialog
- ✅ Delete payouts with confirmation
- ✅ Real-time notifications (toast messages)
- ✅ Auto-refresh every 30 seconds
- ✅ Mobile-friendly interface
- ✅ Loading states and error handling

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/payouts` | Get all payouts |
| POST | `/payouts` | Create new payout |
| GET | `/payouts/<id>` | Get specific payout |
| PATCH | `/payouts/<id>/status` | Update payout status |
| DELETE | `/payouts/<id>` | Delete payout |
| GET | `/health` | Health check |

## 💾 Database Schema

```sql
Payout Table:
- id (Integer, Primary Key)
- user_id (String, Required)
- amount (Float, Required)
- status (String, Default: "Pending")
- description (String, Optional)
- created_at (DateTime, Auto-generated)
```

## 🎨 Usage Guide

1. **Access the application** at http://localhost:8000
2. **Create a payout** using the form at the top
3. **View payouts** in the cards below
4. **Update status** by clicking "Update Status" button
5. **Delete payouts** by clicking the "Delete" button

## 🔧 Technology Stack

**Backend:**
- Python 3.x
- Flask (Web framework)
- Flask-SQLAlchemy (ORM)
- Flask-CORS (Cross-origin requests)
- SQLite (Database)

**Frontend:**
- HTML5
- CSS3 (Modern grid/flexbox layout)
- Vanilla JavaScript (ES6+)
- Font Awesome (Icons)

## 🛠️ Requirements

- Python 3.7 or higher
- Modern web browser
- Internet connection (for Font Awesome icons)

## 📝 Status Options

- **Pending** - Default status for new payouts
- **Completed** - Successfully processed payouts
- **Failed** - Failed or rejected payouts

## 🔒 Error Handling

The application includes comprehensive error handling:
- Backend validation for required fields
- Frontend connection error detection
- User-friendly error messages
- Graceful degradation when backend is offline

## 🎯 Future Enhancements

- User authentication
- Payout history and filtering
- Export functionality
- Email notifications
- Payment gateway integration
- Admin dashboard
- API rate limiting

---

**Enjoy managing your payouts!** 🎉

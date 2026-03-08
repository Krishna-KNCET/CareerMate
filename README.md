# CareerMate (Flask + SQLite)

CareerMate is a student-focused full stack web app with:
- Authentication (user + admin)
- OTP-based phone verification (Twilio or local test mode)
- Career resources catalog
- Learning tracker dashboard
- AI chat assistant for students/teachers
- Admin database viewer

## Tech Stack
- Backend: Flask, SQLite
- Frontend: Jinja templates, HTML, CSS
- Auth: Session-based login + password hashing

## Project Structure
- `app.py` - main Flask app
- `templates/` - UI templates
- `static/style.css` - app styling
- `database.db` - SQLite database (auto-created)
- `requirements.txt` - Python dependencies

## Run Terms (Local)

### 1) Create and activate virtual environment
Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies
```powershell
pip install -r requirements.txt
```

### 3) Configure environment (recommended)
Create a `.env` file (or set environment vars in shell):
```env
FLASK_SECRET_KEY=replace-with-a-strong-random-secret
ADMIN_USERNAME=admin
ADMIN_PASSWORD=admin123

# Optional: Twilio for real OTP SMS
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=

# Optional: Google Gemini for live AI chat responses
GEMINI_API_KEY=
GEMINI_MODEL=gemini-1.5-flash
```

If Twilio values are not set, OTP falls back to console test mode.
If OpenAI key is not set, chat uses a built-in local guidance fallback.

### 4) Start the application
```powershell
python app.py
```

### 5) Open in browser
- `http://127.0.0.1:5000`

## Default Admin Login
- Username: value of `ADMIN_USERNAME` (default `admin`)
- Password: value of `ADMIN_PASSWORD` (default `admin123`)

## Main Routes
- `/` - Homepage
- `/register` - User registration
- `/login` - User login flow
- `/dashboard` - User dashboard
- `/careers` - Career paths
- `/tracker` - Learning tracker
- `/chat` - AI chat assistant
- `/admin/login` - Admin login flow
- `/database-viewer` - Admin DB viewer

## Notes
- Database schema is initialized automatically on app start.
- For production, use a proper WSGI server and persistent secret management.

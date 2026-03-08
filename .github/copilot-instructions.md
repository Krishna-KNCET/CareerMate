# CareerMate AI Agent Instructions

## Project Overview
**CareerMate** is a Flask-based student career guidance platform with session-based authentication, database-driven resources, and multi-tier user roles (student/admin). Core tech: Flask, SQLite (primary), MySQL (alternative), Werkzeug security.

## Architecture & Data Flow

### Key Components
1. **[app.py](../app.py)** - Main Flask app (765 lines)
   - Authentication routes (login, register, OTP verification)
   - Content routes (dashboard, careers, resources, tracker)
   - Admin routes (admin login, database viewer)
   - Database initialization & OTP helper functions

2. **[app_mysql.py](../app_mysql.py)** - Alternative MySQL backend
   - Same routes/logic but uses MySQL instead of SQLite
   - Demonstrates multi-database capability without code duplication

3. **[templates/](../templates/)** - Jinja2 HTML templates
   - **[base.html](../templates/base.html)** - Navigation, sidebar, session awareness
   - **Auth templates**: login.html, login_username.html, login_password.html, register.html, verify_otp.html
   - **Feature templates**: dashboard.html, careers.html, resources.html, tracker.html
   - **Admin**: database_viewer.html, admin_login*.html

4. **Database Schema**
   - **users** - id, username, password (hashed), is_admin, name, email, phone_number, phone_verified
   - **otp_codes** - id, phone_number, otp_code, created_at, expires_at, is_used
   - **resources** - id, career_name, resource_type, title, link
   - **tracker** - id, user_id, date, resource, goal, status, notes

### Critical Data Flows
- **Registration**: Form validation → OTP generation → Phone verification → User creation in DB
- **Login**: Username check (step 1) → Password validation (step 2) → Session creation
- **Admin Access**: Two-step admin login → Redirect to `/database-viewer` (view-only)
- **OTP System**: 6-digit code, 5-minute expiry, marks used after verification, prevents reuse

## Development Patterns & Conventions

### Authentication Pattern
- **Decorators**: `@login_required` wraps protected routes; `@admin_required` for admin-only
- **Session Management**: Session stored with `session['user_id']`, `session['username']`, `session['is_admin']`
- **Password Security**: Use `werkzeug.security.generate_password_hash()` and `check_password_hash()` (already imported)
- **OTP Validation**: Always check expiry datetime before accepting code; mark as used immediately after verification

### Database Pattern (SQLite Primary)
```python
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  # Enable dict-like access
    return conn
```
- Always close connections: `conn.close()`
- Use parameterized queries to prevent SQL injection: `cursor.execute("... WHERE id = ?", (value,))`
- Initialize tables in `init_db()` with ALTER TABLE fallbacks for migrations

### Form Validation Pattern
- **Client-side**: HTML5 `required`, `minlength`, `pattern` attributes
- **Server-side**: Strip whitespace, validate length, check uniqueness before INSERT
- **Error Messages**: Use `flash()` with category ('error', 'success') for user feedback

### Route Structure
- **Public**: `/`, `/login*`, `/register`, `/verify-otp`, `/resend-otp`
- **Student (login_required)**: `/dashboard`, `/careers`, `/resources/<career>`, `/tracker`, `/how-it-works`, `/contact`, `/logout`
- **Admin (admin_required)**: `/admin/login*`, `/database-viewer`

## Critical Implementation Details

### OTP System
- **Generation**: `generate_otp()` → 6 random digits
- **Storage**: `save_otp()` stores with `expires_at = datetime.now() + timedelta(minutes=5)`
- **Console Output**: `send_otp()` prints OTP to console for testing (production needs Twilio/AWS SNS integration)
- **Verification**: `verify_otp()` checks expiry, prevents reuse, returns tuple `(success_bool, message_string)`

### Resource Seeding
Sample resources hardcoded in `init_db()` for 5 careers: Web Developer, Data Scientist, Cybersecurity Analyst, Cloud Architect, UI/UX Designer. Each has YouTube, Website, and Reference types.

### Database Viewer
Admin-only route `/database-viewer` renders [database_viewer.html](../templates/database_viewer.html) showing all tables/records (no export/edit capability currently).

## Before Running

### Setup Commands
```bash
# Windows
python -m venv venv
venv\Scripts\activate
pip install flask  # Also install mysql-connector-python if using app_mysql.py

# Run SQLite version (default)
python app.py
# Access at http://localhost:5000

# Or run MySQL version
python app_mysql.py
```

### Default Credentials (if admin not set via env vars)
- Admin username: `admin`
- Admin password: `admin123`
- Override with `ADMIN_USERNAME` and `ADMIN_PASSWORD` environment variables

### Documentation Reference
- **Quick Start**: [README.md](../README.md)
- **Complete Auth Guide**: [LOGIN_SETUP_GUIDE.md](../LOGIN_SETUP_GUIDE.md)
- **Route Cheat Sheet**: [QUICK_REFERENCE.md](../QUICK_REFERENCE.md)
- **Setup Checklist**: [HOMEPAGE_SETUP.md](../HOMEPAGE_SETUP.md)

## Common Tasks & Patterns

### Adding a New Route
1. Define `@app.route('/path', methods=['GET', 'POST'])` in [app.py](../app.py)
2. Add `@login_required` if student-only, `@admin_required` if admin-only
3. Create corresponding template in [templates/](../templates/) (use [base.html](../templates/base.html) as parent)
4. Reference in navigation in [base.html](../templates/base.html) sidebar

### Adding a New Field to users Table
1. Add `ALTER TABLE users ADD COLUMN ...` in `init_db()` with try/except
2. Update create table statement for fresh installs
3. Handle migration in existing deployments (see phone_verified pattern)

### Handling Forms
- Form data via `request.form.get('field_name').strip()`
- Validate server-side even with HTML5 validation
- Use `flash('message', 'category')` + check `get_flashed_messages()` in template

### Testing OTP Locally
- Check console output when `send_otp()` is called (prints OTP code)
- OTP valid for 5 minutes from generation
- Test resend via `/resend-otp` POST endpoint

## Gotchas & Edge Cases
- **SQLite Row Access**: Use `row['column_name']` not `row.column_name` (enabled via row_factory)
- **String Comparisons in OTP**: OTP stored/compared as string, not integer
- **Admin Flag**: is_admin defaults to 0 (false); check `== 1` explicitly
- **Phone Uniqueness**: phone_number column is UNIQUE; duplicate registrations will fail
- **Session Timeouts**: No explicit logout timeout; session persists until server restart or explicit logout

## File Locations to Remember
- Routes & logic: [app.py](../app.py)
- HTML/UI: [templates/](../templates/), [static/style.css](../static/style.css), [static/css/](../static/css/)
- Schema docs: [mysql_schema.sql](../mysql_schema.sql) (reference for MySQL equivalent)
- Troubleshooting: [QUICK_REFERENCE.md](../QUICK_REFERENCE.md) has common issues section

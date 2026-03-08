# Database Viewer Guide

## Admin Access Setup

The database viewer is now **admin-only** for security. Only admin users can view all database records.

### Default Admin Credentials
- **Username:** `admin`
- **Password:** `admin123`

### Custom Admin Credentials
Set environment variables before running:
```powershell
$env:ADMIN_USERNAME = "youradmin"
$env:ADMIN_PASSWORD = "yourpassword"
python app.py
```

## Viewing Database

### Option 1: Web Interface (Recommended)

1. **Start the application:**
   ```powershell
   cd "c:\KRISHNA\program\language\gen ai\career mate"
   python app.py
   ```

2. **Login as admin:**
   - Open: http://127.0.0.1:5000/admin/login
   - Enter admin credentials
   - You'll be redirected to the database viewer

3. **View full details:**
   - Click on any row in any table to see complete information
   - A modal popup will show all fields
   - Links are clickable and open in new tabs
   - Full text is visible (no truncation)

### Option 2: Terminal Viewer

For quick command-line viewing:
```powershell
cd "c:\KRISHNA\program\language\gen ai\career mate"
python view_database.py
```

**Features:**
- Shows all database tables with full information
- Complete URLs and text (no truncation)
- Admin status for users
- Full goal descriptions and notes
- Grouped by sections

## Database Tables

### Users Table
- **ID:** Unique identifier
- **Username:** Login name
- **Admin:** Yes/No (admin privileges)

### Resources Table
- **ID:** Unique identifier
- **Career:** Career path name
- **Type:** YouTube, Website, or Reference
- **Title:** Resource name
- **Link:** Full URL (clickable in web view)

### Tracker Table
- **ID:** Unique identifier
- **User:** Username who created the entry
- **Date:** Entry date
- **Resource:** What was studied
- **Goal:** Learning objective
- **Status:** Completed, In Progress, or Pending
- **Notes:** Additional details

## Security Note

Regular users cannot access `/database-viewer`. They will be redirected to the admin login page if they try. Only users with `is_admin = 1` in the database can view all records.

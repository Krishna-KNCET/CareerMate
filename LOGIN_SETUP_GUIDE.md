# CareerMate Login & Registration Setup Guide

## Overview
Your CareerMate application now has a fully functional authentication system with separate login paths for **Students**, **Admins**, and a **Registration** system for new users.

---

## 📋 Homepage Setup

### Main Landing Page (`/`)
The homepage at `http://localhost:5000/` features:

#### 1. **Header Navigation**
- Logo with branding
- Links to Features and Contact sections
- Responsive design for all devices

#### 2. **Hero Section**
- Main headline: "Welcome to CareerMate"
- Subtitle: "Your Personalized Career Guidance & Development Platform"
- 4 Feature boxes highlighting:
  - 🎯 Career Paths
  - 📚 Resources
  - 📊 Progress Tracker
  - 💡 Expert Guidance

#### 3. **Access Your Account Section**
Two distinct login buttons:

##### **Student/User Login** (Green button)
- **Route:** `/login`
- **Icon:** 👤
- **Label:** "Student Login"
- **Flow:**
  1. Enter username (Step 1)
  2. Enter password (Step 2)
  3. Access dashboard after successful login

##### **Admin Panel** (Orange button)
- **Route:** `/admin/login`
- **Icon:** 🔐
- **Label:** "Admin Panel"
- **Flow:**
  1. Enter admin username (restricted to admin accounts only)
  2. Enter admin password
  3. Access database viewer and admin tools

#### 4. **New User Registration Section**
- **Route:** `/register`
- **Icon:** ✨
- **Label:** "Create Account"
- **Features:**
  - Full name entry
  - Username selection (min 3 characters)
  - Email address
  - Password creation (min 6 characters)
  - Automatic account creation
  - Redirects to login after successful registration

---

## 🔐 Authentication Routes

### Student Login Flow
```
/ (Homepage)
  ↓
/login → /login/username → /login/password → /dashboard
```

**Files Involved:**
- `templates/login_username.html` - Username input with step indicator
- `templates/login_password.html` - Password verification
- `app.py` - Routes: `/login`, `/login/username`, `/login/password`

### Admin Login Flow
```
/ (Homepage)
  ↓
/admin/login → /admin/login/username → /admin/login/password → /database_viewer
```

**Files Involved:**
- `templates/admin_login_username.html` - Admin username input
- `templates/admin_login_password.html` - Admin password verification
- `app.py` - Routes: `/admin/login`, `/admin/login/username`, `/admin/login/password`

### Registration Flow
```
/ (Homepage)
  ↓
/register → Account Created → /login → Dashboard
```

**Files Involved:**
- `templates/register.html` - Registration form
- `app.py` - Route: `/register`

---

## 📝 Registration Page Details

### Form Fields
| Field | Type | Requirements |
|-------|------|--------------|
| Full Name | Text | Required |
| Username | Text | Min 3 characters, unique |
| Email | Email | Valid email format |
| Password | Password | Min 6 characters |

### Validation
- ✅ Duplicate username prevention
- ✅ Minimum password length enforcement
- ✅ Email format validation
- ✅ Required field checks
- ✅ User-friendly error messages

### Database
- New users stored in `users` table
- Password hashed using werkzeug security
- `is_admin` field defaults to 0 (student account)

---

## 🎨 UI/UX Features

### Homepage Styling
- **Gradient Background:** Purple to pink gradient with animated effects
- **Responsive Layout:** Mobile-first design for all screen sizes
- **Button Styles:**
  - Student Login: Green gradient with shadow effects
  - Admin Login: Orange gradient with shadow effects
  - Create Account: Blue gradient with shine effect
  - All buttons have hover animations and transformations

### Login Pages Styling
- **Card-based Layout:** Centered login forms for better UX
- **Step Indicators:** Visual progress during multi-step login
- **Form Styling:**
  - Labeled input fields
  - Helpful placeholders
  - Input hints for guidance
  - Error alerts with color coding
  - Success messages after actions

### Responsive Breakpoints
- **Desktop (> 768px):** Full sidebar, all text visible
- **Tablet (< 768px):** Optimized layout, smaller fonts
- **Mobile (< 480px):** Mobile-first design, simplified navigation

---

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    is_admin INTEGER NOT NULL DEFAULT 0
)
```

### User Types
1. **Student Account** (`is_admin = 0`)
   - Login via `/login`
   - Access to: Dashboard, Career Paths, Resources, Tracker, Contact, Database Viewer
   - Limited to personal data only

2. **Admin Account** (`is_admin = 1`)
   - Login via `/admin/login`
   - Access to: Database Viewer, Admin Panel
   - Full database access and management

---

## 🚀 Quick Start for Users

### For New Students
1. Visit homepage: `http://localhost:5000/`
2. Click **"Create Account"** button
3. Fill in registration form
4. Click **"Create Account"**
5. You'll be redirected to login page
6. Use your credentials to login
7. Access full dashboard and features

### For Admins
1. Visit homepage: `http://localhost:5000/`
2. Click **"Admin Panel"** button
3. Enter admin credentials (created during setup)
4. Access database viewer and management tools

---

## 🔑 Default Admin Credentials

**Username:** `admin`  
**Password:** `admin123` (as configured in environment)

⚠️ **Security Note:** Change these credentials in production!

---

## 🛡️ Security Features

- ✅ Password hashing using werkzeug security
- ✅ Session-based authentication
- ✅ Login required decorators on protected routes
- ✅ Admin-only access controls
- ✅ Form validation and sanitization
- ✅ Unique username enforcement
- ✅ Logout functionality with session clearing

---

## 📱 Sidebar Navigation

When logged in, users see a GitHub-style left sidebar with:

### For Students
- **Main Section:** Dashboard, Career Paths, Daily Tracker
- **Resources Section:** How It Works, Contact Us, Database
- **Account Section:** Home, Logout

### For Admins
- Same sidebar structure but leads to admin-specific pages

---

## 🔗 Important Routes

| Route | Method | Purpose | Auth Required |
|-------|--------|---------|----------------|
| `/` | GET | Homepage | No |
| `/register` | GET/POST | User registration | No |
| `/login` | GET/POST | Redirect to login username | No |
| `/login/username` | GET/POST | Student login step 1 | No |
| `/login/password` | GET/POST | Student login step 2 | No |
| `/admin/login` | GET/POST | Redirect to admin login | No |
| `/admin/login/username` | GET/POST | Admin login step 1 | No |
| `/admin/login/password` | GET/POST | Admin login step 2 | No |
| `/dashboard` | GET | User dashboard | Yes (Student) |
| `/logout` | GET | Clear session & logout | Yes |
| `/database_viewer` | GET/POST | Database management | Yes (Admin) |

---

## ✨ What's New

### Enhanced Homepage
- Clear visual separation between login options
- "Create Account" button prominently displayed
- Differentiated styling for student vs admin access
- Mobile-responsive design

### Improved Registration
- Comprehensive form fields
- Real-time validation messages
- Email verification support
- Secure password handling

### Better UX
- Step-by-step login process
- Clear error messages
- Success confirmations
- Intuitive navigation

---

## 🐛 Troubleshooting

### "Username not found" error
- Check that username is spelled correctly
- Ensure account was created via registration
- Admin accounts can only login via admin panel

### "Invalid password" error
- Verify password is entered correctly
- Check that CAPS LOCK is not on
- Passwords are case-sensitive

### Can't create account
- Username must be at least 3 characters
- Password must be at least 6 characters
- Email must be in valid format (user@domain.com)
- Username must be unique (not already taken)

### Admin can't login
- Ensure using admin login route (`/admin/login`)
- Verify admin account exists in database
- Check correct admin username and password

---

## 📞 Support

For issues or questions:
1. Check console for error messages
2. Review error flash messages on pages
3. Check database for user accounts
4. Review Flask debug mode output

---

**Last Updated:** January 11, 2026  
**Version:** 1.0  
**Application:** CareerMate

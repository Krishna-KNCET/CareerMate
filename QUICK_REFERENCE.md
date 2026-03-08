# 🎯 CareerMate Authentication - Quick Reference

## Homepage Entry Points

### 🏠 Main Landing Page
- **URL:** `http://localhost:5000/`
- **Features:** Hero section, feature boxes, call-to-action buttons

---

## 👤 STUDENT LOGIN

### Route: `/login`

**Step 1: Enter Username**
- **URL:** `/login/username`
- **Form Field:** Username
- **Minimum Length:** 3 characters
- **Requirements:** Account must exist and be student (not admin)

**Step 2: Enter Password**
- **URL:** `/login/password`
- **Form Field:** Password
- **Minimum Length:** 6 characters
- **Requirements:** Must match hashed password in database

**On Success:**
- ✅ Redirected to `/dashboard`
- ✅ Session created with user_id and username
- ✅ Sidebar navigation available

**Error Messages:**
- ❌ "Username not found" → Create account via registration
- ❌ "Invalid password" → Try again with correct password

---

## 🔐 ADMIN LOGIN

### Route: `/admin/login`

**Admin Login Form:**
- **URL:** `/admin/login`
- **Username Field:** Admin username
- **Password Field:** Admin password
- **Requirements:** User must have `is_admin = 1` in database

**On Success:**
- ✅ Redirected to `/database_viewer`
- ✅ Session created with admin flag
- ✅ Full database access enabled

**Error Messages:**
- ❌ "Admin account not found" → Contact system administrator
- ❌ "Invalid admin password" → Try again with correct password

**Default Credentials:**
```
Username: admin
Password: admin123
```

---

## ✨ STUDENT REGISTRATION

### Route: `/register`

**Required Fields:**
1. **Full Name** - Any text, required
2. **Username** - 3+ characters, must be unique
3. **Email** - Valid email format (example@domain.com)
4. **Password** - 6+ characters, case-sensitive

**Validation Rules:**
```
Full Name:
  - Required ✓
  
Username:
  - Minimum 3 characters ✓
  - Must be unique (not taken) ✓
  - Alphanumeric recommended ✓
  
Email:
  - Valid format (user@domain.com) ✓
  - Required ✓
  
Password:
  - Minimum 6 characters ✓
  - Case-sensitive ✓
  - Special characters optional ✓
```

**On Success:**
- ✅ New account created
- ✅ Account set as student (is_admin = 0)
- ✅ Redirected to `/login`
- ✅ Message: "Account created successfully! Please login."

**Error Scenarios:**
- ❌ Username already exists → Choose different username
- ❌ Password too short → Use 6+ characters
- ❌ Invalid email → Use proper email format

---

## 🔗 Complete URL Map

| Purpose | URL | Method | Requires Login |
|---------|-----|--------|----------------|
| Homepage | `/` | GET | No |
| Student Login (Username) | `/login/username` | GET, POST | No |
| Student Login (Password) | `/login/password` | GET, POST | No |
| Admin Login | `/admin/login` | GET, POST | No |
| Admin Login (Username) | `/admin/login/username` | GET, POST | No |
| Admin Login (Password) | `/admin/login/password` | GET, POST | No |
| Register Account | `/register` | GET, POST | No |
| Student Dashboard | `/dashboard` | GET | Yes (Student) |
| Career Paths | `/careers` | GET | Yes (Student) |
| Daily Tracker | `/tracker` | GET | Yes (Student) |
| Resources | `/resources/<career>` | GET | Yes (Student) |
| Database Viewer | `/database_viewer` | GET, POST | Yes (Admin) |
| How It Works | `/how_it_works` | GET | Yes (Student) |
| Contact | `/contact` | GET | Yes (Student) |
| Logout | `/logout` | GET | Yes (Any) |

---

## 🎨 Button Colors & Styles

### Homepage Buttons

```
┌──────────────────────────────────┐
│ Student Login (Green)            │
│ Background: #10b981              │
│ Hover: #059669                   │
│ Shadow: Box shadow on hover      │
│ Animation: Lift effect           │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│ Admin Panel (Orange)             │
│ Background: #f59e0b              │
│ Hover: #d97706                   │
│ Shadow: Box shadow on hover      │
│ Animation: Lift effect           │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│ Create Account (Blue)            │
│ Background: Gradient #3b82f6     │
│ Hover: Lighter blue              │
│ Shadow: Box shadow on hover      │
│ Animation: Scale effect          │
└──────────────────────────────────┘
```

---

## 📊 Database Structure

### Users Table
```sql
users (
  id INTEGER PRIMARY KEY,
  username TEXT UNIQUE NOT NULL,
  password TEXT NOT NULL (hashed),
  is_admin INTEGER (0 = student, 1 = admin)
)
```

---

## 🔑 Session Variables

After successful login:

**Student Login Session:**
```
session['user_id'] = <student_id>
session['username'] = <username>
session['is_admin'] = 0
```

**Admin Login Session:**
```
session['user_id'] = <admin_id>
session['username'] = <admin_username>
session['is_admin'] = 1
```

---

## ✅ Testing Checklist

### Student Registration Flow
- [ ] Navigate to `/register`
- [ ] Fill all form fields correctly
- [ ] Verify form validates inputs
- [ ] Create account
- [ ] Redirected to login page
- [ ] Login with new credentials
- [ ] Access dashboard

### Student Login Flow
- [ ] Navigate to `/login`
- [ ] Enter valid username (Step 1)
- [ ] Verify step indicator updates
- [ ] Enter correct password (Step 2)
- [ ] Verify redirect to dashboard
- [ ] Verify sidebar navigation visible

### Admin Login Flow
- [ ] Navigate to `/admin/login`
- [ ] Enter admin username and password
- [ ] Verify redirect to database viewer
- [ ] Verify admin access granted

### Error Handling
- [ ] Test invalid username (student login)
- [ ] Test invalid password (student login)
- [ ] Test duplicate username (registration)
- [ ] Test password too short (registration)
- [ ] Test invalid email (registration)

### Logout Flow
- [ ] Click logout button
- [ ] Verify redirect to homepage
- [ ] Verify session cleared
- [ ] Test accessing protected route

---

## 🚨 Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| "Username not found" | User doesn't exist | Register new account first |
| "Invalid password" | Wrong password | Check caps lock, re-enter |
| "Username already exists" | Username taken | Choose unique username |
| "Password too short" | < 6 characters | Use 6+ character password |
| Can't access dashboard | Not logged in | Login first |
| Admin login not working | Using student route | Use `/admin/login` route |
| Can't register | Form validation fails | Check all field requirements |

---

## 📱 Mobile Responsiveness

- ✅ **Homepage:** Fully responsive, buttons stack on mobile
- ✅ **Forms:** Single column layout on mobile
- ✅ **Sidebar:** Hamburger menu on mobile (< 768px)
- ✅ **Buttons:** Full width on mobile devices
- ✅ **Text:** Readable font sizes on all devices

---

## 🔒 Security Checklist

- ✅ Passwords hashed using werkzeug.security
- ✅ Session-based authentication
- ✅ Login required decorators on protected routes
- ✅ Admin-only access controls
- ✅ Unique username enforcement
- ✅ Email validation on registration
- ✅ Password minimum length enforced
- ✅ Logout clears all session data

---

## 🎯 Key Features Summary

### For Students
- ✅ Easy registration with email
- ✅ Secure two-step login
- ✅ Personal dashboard
- ✅ Career path exploration
- ✅ Resource access
- ✅ Progress tracking
- ✅ Logout functionality

### For Admins
- ✅ Secure admin login
- ✅ Database viewer access
- ✅ User management (via database viewer)
- ✅ Complete data control

### For Everyone
- ✅ Beautiful responsive design
- ✅ Clear error messages
- ✅ Smooth transitions
- ✅ Intuitive navigation
- ✅ Mobile-friendly interface

---

## 📞 Quick Support

**Problem: Can't login?**
- Verify username exists (via registration or admin create)
- Check password (case-sensitive)
- Try logging out first, then back in

**Problem: Forgot password?**
- Current system requires creating new account
- Future: Implement password reset via email

**Problem: Need to be admin?**
- Contact system administrator
- Admin accounts created by system admin in database

**Problem: Account creation failed?**
- Check all fields filled correctly
- Verify username is unique
- Verify password is 6+ characters
- Try refresh and try again

---

**Last Updated:** January 11, 2026  
**Status:** ✅ Production Ready  
**Version:** 1.0

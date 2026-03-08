# 🎯 Quick Start: Phone OTP Verification

## 🚀 How to Use the New Feature

### Step 1: Access Registration
```
1. Open browser: http://localhost:5000
2. Click "✨ Create Account" button
```

### Step 2: Fill Registration Form
```
┌─────────────────────────────────────────┐
│  📝 Join CareerMate                     │
│  Start your career journey              │
├─────────────────────────────────────────┤
│  Full Name:     [John Doe          ]   │
│  Username:      [johndoe           ]   │
│  Email:         [john@example.com  ]   │
│  Phone Number:  [+1234567890       ]   │ ← NEW!
│                 📱 You'll receive OTP   │
│  Password:      [••••••••          ]   │
│                                         │
│  [Create Account & Send OTP]            │
└─────────────────────────────────────────┘
```

### Step 3: Check Console for OTP
After submitting, check your terminal/console:
```
==================================================
📱 OTP VERIFICATION
==================================================
Phone: +1234567890
OTP Code: 123456  ← Copy this code
Expires in: 5 minutes
==================================================
```

### Step 4: Enter OTP
```
┌─────────────────────────────────────────┐
│  📱 Verify Your Phone                   │
│  Enter the OTP sent to your phone       │
├─────────────────────────────────────────┤
│  OTP sent to: +1234567890               │
│                                         │
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐  │
│  │ 1 │ │ 2 │ │ 3 │ │ 4 │ │ 5 │ │ 6 │  │
│  └───┘ └───┘ └───┘ └───┘ └───┘ └───┘  │
│                                         │
│  ⏰ OTP expires in 4:35                 │
│                                         │
│  [Verify OTP]                           │
│                                         │
│  Didn't receive? [Resend OTP]           │
└─────────────────────────────────────────┘
```

### Step 5: Success!
```
✅ Phone verified! Account created successfully.
→ Redirected to login page
→ Login with your credentials
→ Access your dashboard
```

---

## 🎮 Quick Test

### Test User Registration
1. **Name:** Test User
2. **Username:** testuser123
3. **Email:** test@example.com
4. **Phone:** +1234567890
5. **Password:** test123

### Get OTP from Console
Check terminal output for 6-digit code

### Enter OTP
Type the 6 digits in the verification page

### Login
Use testuser123 / test123 to login

---

## 🔧 Features

✅ **Auto-Advance**: Type one digit, automatically moves to next box  
✅ **Backspace**: Automatically moves to previous box  
✅ **Paste Support**: Paste 6-digit code, fills all boxes  
✅ **Timer**: 5-minute countdown with visual feedback  
✅ **Resend**: Get new OTP after 1 minute  
✅ **Validation**: Real-time error messages  

---

## 📱 Phone Number Format

**Accepted:**
- `+1234567890` (with country code)
- `1234567890` (without country code)
- Must be 10-15 digits

**Not Accepted:**
- `123-456-7890` (no dashes)
- `(123) 456-7890` (no parentheses)

---

## 🐛 Troubleshooting

**Can't see OTP?**
→ Check the terminal/console where Flask is running

**OTP Expired?**
→ Click "Resend OTP" and get a new code

**Resend button disabled?**
→ Wait 1 minute after initial OTP

**Phone already registered?**
→ Use a different phone number or login

---

## 🎉 That's It!

Simple 5-step registration with phone verification!

For detailed documentation, see: [OTP_VERIFICATION_GUIDE.md](OTP_VERIFICATION_GUIDE.md)

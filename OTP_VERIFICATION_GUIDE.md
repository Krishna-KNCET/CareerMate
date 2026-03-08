# 📱 Phone Number OTP Verification Guide

## ✅ Feature Overview

CareerMate now includes **Phone Number Verification with OTP (One-Time Password)** during user registration! This adds an extra layer of security and ensures that users provide valid phone numbers.

---

## 🎯 What's New?

### Registration Process Flow

```
┌────────────────────────────────────────────────────────────┐
│  STEP 1: Fill Registration Form                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  👤 Full Name                                        │ │
│  │  🔤 Username                                         │ │
│  │  ✉️  Email Address                                   │ │
│  │  📱 Phone Number  ← NEW!                            │ │
│  │  🔐 Password                                         │ │
│  │                                                      │ │
│  │  [Create Account & Send OTP]                        │ │
│  └──────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────┘
                        ↓
┌────────────────────────────────────────────────────────────┐
│  STEP 2: OTP Generation & Sending                          │
│  • 6-digit OTP generated automatically                     │
│  • OTP sent to phone number (displayed in console)         │
│  • OTP expires in 5 minutes                                │
│  • User data stored temporarily in session                 │
└────────────────────────────────────────────────────────────┘
                        ↓
┌────────────────────────────────────────────────────────────┐
│  STEP 3: Verify OTP                                        │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  📱 OTP sent to: +1234567890                        │ │
│  │                                                      │ │
│  │     ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐           │ │
│  │     │ 1 │ │ 2 │ │ 3 │ │ 4 │ │ 5 │ │ 6 │           │ │
│  │     └───┘ └───┘ └───┘ └───┘ └───┘ └───┘           │ │
│  │                                                      │ │
│  │     ⏰ OTP expires in 4:35                          │ │
│  │                                                      │ │
│  │     [Verify OTP]                                    │ │
│  │                                                      │ │
│  │     Didn't receive? [Resend OTP]                    │ │
│  └──────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────┘
                        ↓
┌────────────────────────────────────────────────────────────┐
│  STEP 4: Account Creation                                  │
│  ✅ OTP Verified Successfully!                             │
│  ✅ Account Created                                        │
│  ✅ Phone Number Marked as Verified                        │
│  → Redirect to Login Page                                  │
└────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Technical Implementation

### Database Schema Updates

#### **Users Table** - New Columns
```sql
- name TEXT                    -- User's full name
- email TEXT                   -- User's email address
- phone_number TEXT UNIQUE     -- Phone number (unique)
- phone_verified INTEGER       -- 0 = Not verified, 1 = Verified
```

#### **OTP Codes Table** - New Table
```sql
CREATE TABLE otp_codes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    phone_number TEXT NOT NULL,
    otp_code TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP NOT NULL,
    is_used INTEGER NOT NULL DEFAULT 0
)
```

### Key Functions

1. **`generate_otp()`** - Generates a 6-digit random OTP
2. **`save_otp(phone, otp)`** - Saves OTP to database with 5-minute expiry
3. **`send_otp(phone, otp)`** - Simulates SMS sending (prints to console)
4. **`verify_otp(phone, otp)`** - Validates OTP code

---

## 📋 Feature Details

### 1. Registration Form Updates

**New Field Added:**
```html
<input type="tel" 
       name="phone" 
       placeholder="Enter your phone number (e.g., +1234567890)" 
       pattern="[\+]?[0-9]{10,15}" 
       required>
```

**Validation:**
- ✅ Must be 10-15 digits
- ✅ Can include country code with +
- ✅ Must be unique (not already registered)

### 2. OTP Verification Page

**Features:**
- 🎨 6 individual input boxes for OTP digits
- ⏰ Live countdown timer (5 minutes)
- 🔄 Auto-advance to next input on digit entry
- ⌫ Backspace support to go to previous input
- 📋 Paste support (automatically fills all 6 digits)
- 🔁 Resend OTP option (enabled after 1 minute)

**UX Enhancements:**
- Auto-focus on first input
- Smooth transitions
- Clear error messages
- Visual feedback

### 3. Security Features

✅ **OTP Expiration**
- OTP expires after 5 minutes
- Expired OTPs cannot be used
- Clear error message if expired

✅ **Single Use**
- Each OTP can only be used once
- Marked as "used" after verification
- Cannot reuse the same OTP

✅ **Temporary Storage**
- User data stored in session (not database)
- Account only created after OTP verification
- Session cleared after successful registration

✅ **Rate Limiting**
- Resend OTP disabled for first minute
- Prevents spam/abuse

---

## 🚀 How to Use

### For End Users

1. **Navigate to Registration**
   ```
   Click "Create Account" on homepage
   ```

2. **Fill Registration Form**
   - Enter full name
   - Choose unique username (min 3 chars)
   - Provide email address
   - **Enter phone number** (10-15 digits)
   - Create password (min 6 chars)

3. **Submit & Receive OTP**
   - Click "Create Account & Send OTP"
   - OTP will be displayed in console (for testing)
   - Redirected to OTP verification page

4. **Enter OTP**
   - Type the 6-digit code
   - Watch the countdown timer
   - Click "Verify OTP"

5. **Complete Registration**
   - Account created on successful verification
   - Redirected to login page
   - Login with new credentials

### For Developers (Testing)

**Current Setup:**
- OTP is **printed to console** for testing
- Check the terminal/console running Flask app
- Look for section marked with `📱 OTP VERIFICATION`

**Example Console Output:**
```
==================================================
📱 OTP VERIFICATION
==================================================
Phone: +1234567890
OTP Code: 123456
Expires in: 5 minutes
==================================================
```

---

## 🔌 Production Integration

### SMS Service Integration

To enable actual SMS sending, integrate with an SMS provider:

#### **Option 1: Twilio**
```python
from twilio.rest import Client

def send_otp(phone_number, otp_code):
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    twilio_number = os.getenv('TWILIO_PHONE_NUMBER')
    
    client = Client(account_sid, auth_token)
    
    message = client.messages.create(
        body=f"Your CareerMate verification code is: {otp_code}. Valid for 5 minutes.",
        from_=twilio_number,
        to=phone_number
    )
    
    return True
```

**Install:**
```bash
pip install twilio
```

#### **Option 2: AWS SNS**
```python
import boto3

def send_otp(phone_number, otp_code):
    sns = boto3.client('sns',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY'),
        aws_secret_access_key=os.getenv('AWS_SECRET_KEY'),
        region_name='us-east-1'
    )
    
    sns.publish(
        PhoneNumber=phone_number,
        Message=f"Your CareerMate verification code is: {otp_code}. Valid for 5 minutes."
    )
    
    return True
```

**Install:**
```bash
pip install boto3
```

#### **Option 3: Other Providers**
- **Nexmo/Vonage**
- **MessageBird**
- **Plivo**
- **Firebase Phone Auth**

---

## 🧪 Testing Guide

### Test Scenario 1: Successful Registration
1. Go to `/register`
2. Fill all fields with valid data
3. Submit form
4. Check console for OTP code
5. Enter OTP on verification page
6. Verify account created successfully

### Test Scenario 2: Invalid OTP
1. Complete registration form
2. Receive OTP
3. Enter wrong OTP code
4. Verify error message appears
5. Try again with correct OTP

### Test Scenario 3: Expired OTP
1. Complete registration form
2. Wait 5+ minutes
3. Try to verify OTP
4. Verify expiration error message
5. Click "Resend OTP"
6. Verify with new OTP

### Test Scenario 4: Duplicate Phone Number
1. Register with phone: +1234567890
2. Complete OTP verification
3. Try registering again with same phone
4. Verify error: "Phone number already registered"

### Test Scenario 5: Resend OTP
1. Complete registration form
2. Wait 1 minute
3. Click "Resend OTP"
4. Check console for new OTP
5. Verify with new code

---

## 📊 Database Queries

### Check Registered Phone Numbers
```sql
SELECT username, phone_number, phone_verified 
FROM users 
WHERE phone_verified = 1;
```

### View OTP History
```sql
SELECT phone_number, otp_code, created_at, expires_at, is_used 
FROM otp_codes 
ORDER BY created_at DESC 
LIMIT 10;
```

### Count Verified Users
```sql
SELECT COUNT(*) as verified_users 
FROM users 
WHERE phone_verified = 1;
```

### Clean Up Expired OTPs
```sql
DELETE FROM otp_codes 
WHERE datetime(expires_at) < datetime('now');
```

---

## 🎨 UI/UX Features

### OTP Input Page
- ✨ Clean, modern design
- 📱 Mobile-responsive
- ⌨️ Keyboard navigation support
- 📋 Clipboard paste support
- ⏰ Real-time countdown
- 🔄 Disabled state for resend button
- 🎯 Auto-focus management

### Visual Feedback
- ✅ Success messages in green
- ❌ Error messages in red
- ⏰ Timer in normal state
- 🔴 Timer turns red when expired
- 🔵 Input borders highlight on focus

---

## 🐛 Troubleshooting

### Issue: OTP not showing in console
**Solution:** Make sure Flask app is running in terminal with output visible

### Issue: OTP expired too quickly
**Solution:** Timer is set to 5 minutes. Increase in `save_otp()` function:
```python
expires_at = datetime.now() + timedelta(minutes=10)  # 10 minutes
```

### Issue: Phone number validation fails
**Solution:** Ensure phone number has 10-15 digits. Format: `+1234567890` or `1234567890`

### Issue: Resend OTP not working
**Solution:** Wait at least 1 minute after initial OTP. Check browser console for errors.

### Issue: Session lost after page refresh
**Solution:** This is expected. Session data is temporary. User must restart registration if page is refreshed.

---

## 🔐 Security Considerations

✅ **Implemented:**
- Password hashing (werkzeug)
- OTP expiration (5 minutes)
- Single-use OTP codes
- Unique phone number constraint
- Temporary session storage

⚠️ **Consider Adding:**
- Rate limiting on OTP requests
- Max failed attempt tracking
- IP-based request throttling
- CAPTCHA on registration
- Phone number format validation
- Country code verification

---

## 📈 Future Enhancements

1. **Phone Number Country Detection**
   - Auto-detect country code
   - Format validation per country

2. **SMS Cost Tracking**
   - Log SMS sent count
   - Cost estimation dashboard

3. **Alternative Verification**
   - Email verification option
   - Authenticator app support

4. **Multi-Factor Authentication**
   - Use verified phone for login MFA
   - Backup codes generation

5. **User Profile Phone Management**
   - Change phone number feature
   - Re-verification on change

---

## 📝 API Endpoints

### Registration Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/register` | GET | Display registration form |
| `/register` | POST | Submit registration & send OTP |
| `/verify-otp` | GET | Display OTP verification page |
| `/verify-otp` | POST | Verify OTP & create account |
| `/resend-otp` | POST | Generate & send new OTP (JSON) |

---

## ✅ Testing Checklist

- [ ] Registration form displays phone field
- [ ] Phone validation works correctly
- [ ] OTP generates 6 random digits
- [ ] OTP displays in console
- [ ] Verification page loads correctly
- [ ] 6 OTP inputs work independently
- [ ] Auto-advance between inputs works
- [ ] Backspace navigation works
- [ ] Paste functionality works
- [ ] Countdown timer displays correctly
- [ ] Timer expires at 0:00
- [ ] Resend OTP button enables after 1 min
- [ ] Resend generates new OTP
- [ ] Valid OTP creates account
- [ ] Invalid OTP shows error
- [ ] Expired OTP shows error
- [ ] Used OTP cannot be reused
- [ ] Duplicate phone number rejected
- [ ] Phone verified flag set to 1
- [ ] Session cleared after success
- [ ] Redirect to login works

---

## 📞 Example Phone Numbers for Testing

**Valid Formats:**
```
+1234567890
1234567890
+919876543210
447700900123
```

**Invalid Formats:**
```
123-456-7890  (contains dashes)
(123) 456-7890  (contains parentheses)
12345  (too short)
```

---

## 🎉 Success!

Your CareerMate registration now includes secure phone verification with OTP! 

**Benefits:**
- ✅ Enhanced security
- ✅ Verified user contact info
- ✅ Professional user onboarding
- ✅ Reduced fake accounts
- ✅ Better user engagement

---

**Created:** January 22, 2026  
**Feature Status:** ✅ FULLY IMPLEMENTED  
**Ready for:** Testing & Production Integration

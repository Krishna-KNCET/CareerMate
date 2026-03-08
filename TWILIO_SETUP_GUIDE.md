# 📱 Twilio SMS Setup Guide for CareerMate

## Overview
Your CareerMate application now sends real OTP codes via SMS using Twilio. Follow this guide to configure Twilio and start sending SMS.

---

## 🚀 Quick Setup (3 Steps)

### Step 1: Create Twilio Account
1. Go to [https://www.twilio.com/try-twilio](https://www.twilio.com/try-twilio)
2. Sign up for a **FREE** trial account
3. Verify your email and phone number
4. You'll get **$15 free credit** (enough for ~500 SMS)

### Step 2: Get Your Twilio Credentials
After logging in to Twilio Console:

1. **Account SID**: Found on your dashboard
2. **Auth Token**: Click "Show" to reveal it
3. **Phone Number**: Get a free trial number from Twilio

**Example values:**
```
Account SID: YOUR_TWILIO_ACCOUNT_SID
Auth Token: your_auth_token_here_32_chars
Phone Number: +1234567890
```

### Step 3: Configure Environment Variables

#### Option A: Windows PowerShell (Temporary - for current session)
```powershell
$env:TWILIO_ACCOUNT_SID = "YOUR_TWILIO_ACCOUNT_SID"
$env:TWILIO_AUTH_TOKEN = "your_auth_token_here"
$env:TWILIO_PHONE_NUMBER = "+1234567890"
```

#### Option B: Windows Command Prompt (Temporary)
```cmd
set TWILIO_ACCOUNT_SID=YOUR_TWILIO_ACCOUNT_SID
set TWILIO_AUTH_TOKEN=your_auth_token_here
set TWILIO_PHONE_NUMBER=+1234567890
```

#### Option C: Permanent Environment Variables (Windows)
1. Right-click "This PC" → Properties
2. Click "Advanced system settings"
3. Click "Environment Variables"
4. Under "User variables", click "New" and add:
   - Variable: `TWILIO_ACCOUNT_SID`, Value: Your Account SID
   - Variable: `TWILIO_AUTH_TOKEN`, Value: Your Auth Token
   - Variable: `TWILIO_PHONE_NUMBER`, Value: Your Twilio Phone Number
5. Restart your terminal/IDE

#### Option D: Create a .env file (Recommended for Development)
Create a file named `.env` in the project root:
```
TWILIO_ACCOUNT_SID=YOUR_TWILIO_ACCOUNT_SID
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
```

Then install python-dotenv:
```bash
pip install python-dotenv
```

And add to app.py (at the top):
```python
from dotenv import load_dotenv
load_dotenv()
```

---

## 📞 Phone Number Format

### Indian Numbers (Most Common)
- **User enters:** `9095982031` or `+919095982031`
- **App sends to:** `+919095982031` (automatically adds +91 prefix)

### Other Countries
- Make sure phone number starts with `+` and country code
- Example: `+1234567890` (US), `+447700900000` (UK)

---

## 🧪 Testing Without Twilio (Fallback Mode)

If Twilio credentials are not configured, the app automatically falls back to console mode:
- OTP is printed in the terminal
- No SMS is sent
- Perfect for local testing

**You'll see:**
```
==================================================
📱 OTP VERIFICATION (TEST MODE - Configure Twilio for SMS)
==================================================
Phone: 9095982031
OTP Code: 123456
Expires in: 5 minutes
==================================================
```

---

## ✅ Verify Setup is Working

1. Set environment variables with your Twilio credentials
2. Restart the Flask app: `python app.py`
3. Register a new account with your phone number
4. Check terminal for success message:
   ```
   ✅ SMS sent successfully to 9095982031 (SID: SM...)
   ```
5. Check your phone for SMS from Twilio

---

## 🎯 SMS Message Format

Users will receive:
```
Your CareerMate OTP is: 123456. Valid for 5 minutes. Do not share this code with anyone.
```

---

## 💰 Twilio Pricing

### Trial Account (FREE)
- $15 free credit
- Can send ~500 SMS
- Can only send to verified numbers
- Shows "Sent from your Twilio trial account" prefix

### After Trial
- India: ~$0.0070 per SMS
- US: ~$0.0079 per SMS
- Pay as you go, no monthly fees

---

## 🔧 Troubleshooting

### Error: "Unable to create record"
- **Cause**: Phone number not verified in trial account
- **Solution**: Add recipient number to "Verified Caller IDs" in Twilio console

### Error: "The number +919095982031 is unverified"
- **Cause**: Trial account can only send to verified numbers
- **Solution**: Verify the phone number in Twilio console or upgrade account

### Error: "Authenticate"
- **Cause**: Invalid Account SID or Auth Token
- **Solution**: Double-check credentials from Twilio dashboard

### No SMS received
1. Check terminal for success/error message
2. Verify phone number format (should include country code)
3. Check Twilio logs at https://www.twilio.com/console/sms/logs
4. Ensure phone number can receive SMS

### SMS not sending (using fallback)
- **Cause**: Environment variables not set
- **Solution**: Set `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_PHONE_NUMBER`

---

## 🌍 Supported Countries

Twilio supports SMS in 180+ countries including:
- India 🇮🇳
- United States 🇺🇸
- United Kingdom 🇬🇧
- Canada 🇨🇦
- Australia 🇦🇺
- And many more...

Check full list: [https://www.twilio.com/sms/pricing](https://www.twilio.com/sms/pricing)

---

## 🔐 Security Best Practices

1. **Never commit credentials to Git**
   - Add `.env` to `.gitignore`
   - Use environment variables

2. **Rotate Auth Tokens regularly**
   - Generate new tokens in Twilio console
   - Update environment variables

3. **Enable Two-Factor Auth on Twilio**
   - Protect your account
   - Available in Account Settings

4. **Monitor Usage**
   - Check Twilio console regularly
   - Set up usage alerts

---

## 📚 Additional Resources

- **Twilio Docs**: https://www.twilio.com/docs/sms
- **Python SDK**: https://www.twilio.com/docs/libraries/python
- **Support**: https://support.twilio.com

---

## 🎉 You're All Set!

Your CareerMate app is now configured to send real SMS OTPs. Users will receive verification codes directly on their mobile phones!

**Test it now:**
1. Go to http://localhost:5000/register
2. Fill in registration form with your phone number
3. Check your phone for OTP SMS
4. Enter OTP to complete registration

---

**Last Updated**: January 30, 2026  
**Status**: ✅ SMS Integration Active

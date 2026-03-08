from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import os
import random
import string
import json
import requests
from datetime import datetime, timedelta
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None
try:
    from twilio.rest import Client
except ImportError:
    Client = None

if load_dotenv:
    load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'careermate_dev_secret_key')

# Twilio Configuration
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID', '')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN', '')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER', '')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '').strip()
GEMINI_MODEL = os.getenv('GEMINI_MODEL_ID', 'gemini-1.5-flash-001').strip()
GEMINI_MODEL = os.getenv('GEMINI_MODEL_ID', 'gemini-2.0-flash').strip()

# Database connection helper
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Initialize database
def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            is_admin INTEGER NOT NULL DEFAULT 0,
            name TEXT,
            email TEXT,
            phone_number TEXT UNIQUE,
            phone_verified INTEGER NOT NULL DEFAULT 0
        )
    ''')

    # Create OTP table for phone verification
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS otp_codes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone_number TEXT NOT NULL,
            otp_code TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP NOT NULL,
            is_used INTEGER NOT NULL DEFAULT 0
        )
    ''')

    # Ensure all columns exist for upgrades
    try:
        cursor.execute("PRAGMA table_info(users)")
        cols = [row[1] for row in cursor.fetchall()]
        if 'is_admin' not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN is_admin INTEGER NOT NULL DEFAULT 0")
        if 'name' not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN name TEXT")
        if 'email' not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")
        if 'phone_number' not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN phone_number TEXT UNIQUE")
        if 'phone_verified' not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN phone_verified INTEGER NOT NULL DEFAULT 0")
    except Exception:
        pass

    # Remove legacy demo account if present
    cursor.execute("DELETE FROM users WHERE username = 'demo'")

    # Seed admin user if none exists
    cursor.execute("SELECT COUNT(*) FROM users WHERE is_admin = 1")
    if cursor.fetchone()[0] == 0:
        admin_username = os.getenv('ADMIN_USERNAME', 'admin').strip()
        admin_password = os.getenv('ADMIN_PASSWORD', 'admin123').strip()
        try:
            cursor.execute(
                "INSERT INTO users (username, password, is_admin) VALUES (?, ?, 1)",
                (admin_username, generate_password_hash(admin_password))
            )
        except Exception:
            pass
    
    # Create resources table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            career_name TEXT NOT NULL,
            resource_type TEXT NOT NULL,
            title TEXT NOT NULL,
            link TEXT NOT NULL
        )
    ''')
    
    # Create tracker table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tracker (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            resource TEXT,
            goal TEXT NOT NULL,
            status TEXT NOT NULL,
            notes TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    # Create chat messages table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Insert sample resources
    cursor.execute("SELECT COUNT(*) FROM resources")
    if cursor.fetchone()[0] == 0:
        sample_resources = [
            # Software Developer
            ('Software Developer', 'YouTube', 'Python Full Course for Beginners', 'https://www.youtube.com/watch?v=_uQrJ0TkZlc'),
            ('Software Developer', 'YouTube', 'JavaScript Tutorial for Beginners', 'https://www.youtube.com/watch?v=W6NZfCO5SIk'),
            ('Software Developer', 'YouTube', 'Web Development Full Course', 'https://www.youtube.com/watch?v=nu_pCVPKzTk'),
            ('Software Developer', 'Website', 'MDN Web Docs', 'https://developer.mozilla.org/'),
            ('Software Developer', 'Website', 'freeCodeCamp', 'https://www.freecodecamp.org/'),
            ('Software Developer', 'Website', 'W3Schools', 'https://www.w3schools.com/'),
            ('Software Developer', 'Reference', 'Clean Code by Robert C. Martin', 'https://www.oreilly.com/library/view/clean-code/9780136083238/'),
            ('Software Developer', 'Reference', 'The Pragmatic Programmer', 'https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/'),
            
            # Data Analyst
            ('Data Analyst', 'YouTube', 'Data Analysis with Python Full Course', 'https://www.youtube.com/watch?v=r-uOLxNrNk8'),
            ('Data Analyst', 'YouTube', 'Excel for Data Analysis', 'https://www.youtube.com/watch?v=Vl0H-qTclOg'),
            ('Data Analyst', 'YouTube', 'SQL Full Course for Beginners', 'https://www.youtube.com/watch?v=HXV3zeQKqGY'),
            ('Data Analyst', 'Website', 'Kaggle Learn', 'https://www.kaggle.com/learn'),
            ('Data Analyst', 'Website', 'DataCamp', 'https://www.datacamp.com/'),
            ('Data Analyst', 'Website', 'Pandas Documentation', 'https://pandas.pydata.org/docs/'),
            ('Data Analyst', 'Reference', 'Python for Data Analysis - Wes McKinney', 'https://wesmckinney.com/book/'),
            ('Data Analyst', 'Reference', 'Storytelling with Data', 'https://www.storytellingwithdata.com/'),
            
            # AI / ML Engineer
            ('AI / ML Engineer', 'YouTube', 'Machine Learning Full Course', 'https://www.youtube.com/watch?v=GwIo3gDZCVQ'),
            ('AI / ML Engineer', 'YouTube', 'Deep Learning Specialization', 'https://www.youtube.com/watch?v=CS4cs9xVecg'),
            ('AI / ML Engineer', 'YouTube', 'TensorFlow 2.0 Complete Course', 'https://www.youtube.com/watch?v=tPYj3fFJGjk'),
            ('AI / ML Engineer', 'Website', 'fast.ai', 'https://www.fast.ai/'),
            ('AI / ML Engineer', 'Website', 'Google AI Education', 'https://ai.google/education/'),
            ('AI / ML Engineer', 'Website', 'PyTorch Tutorials', 'https://pytorch.org/tutorials/'),
            ('AI / ML Engineer', 'Reference', 'Deep Learning Book - Ian Goodfellow', 'https://www.deeplearningbook.org/'),
            ('AI / ML Engineer', 'Reference', 'Hands-On Machine Learning', 'https://www.oreilly.com/library/view/hands-on-machine-learning/9781492032632/'),
            
            # Cybersecurity Analyst
            ('Cybersecurity Analyst', 'YouTube', 'Cybersecurity Full Course for Beginners', 'https://www.youtube.com/watch?v=U_P23SqJaDc'),
            ('Cybersecurity Analyst', 'YouTube', 'Ethical Hacking Full Course', 'https://www.youtube.com/watch?v=3Kq1MIfTWCE'),
            ('Cybersecurity Analyst', 'YouTube', 'Network Security Tutorial', 'https://www.youtube.com/watch?v=E03gh1huvW4'),
            ('Cybersecurity Analyst', 'Website', 'OWASP Foundation', 'https://owasp.org/'),
            ('Cybersecurity Analyst', 'Website', 'Cybrary', 'https://www.cybrary.it/'),
            ('Cybersecurity Analyst', 'Website', 'Hack The Box', 'https://www.hackthebox.com/'),
            ('Cybersecurity Analyst', 'Reference', 'NIST Cybersecurity Framework', 'https://www.nist.gov/cyberframework'),
            ('Cybersecurity Analyst', 'Reference', 'The Web Application Hackers Handbook', 'https://portswigger.net/web-security/web-application-hackers-handbook'),
            
            # UI/UX Designer
            ('UI/UX Designer', 'YouTube', 'UI/UX Design Tutorial for Beginners', 'https://www.youtube.com/watch?v=c9Wg6Cb_YlU'),
            ('UI/UX Designer', 'YouTube', 'Figma Tutorial Complete Course', 'https://www.youtube.com/watch?v=jwCmIBJ8Jtc'),
            ('UI/UX Designer', 'YouTube', 'UX Design Process Explained', 'https://www.youtube.com/watch?v=Um3BhY0oS2c'),
            ('UI/UX Designer', 'Website', 'Nielsen Norman Group', 'https://www.nngroup.com/'),
            ('UI/UX Designer', 'Website', 'Figma Learn', 'https://www.figma.com/resources/learn-design/'),
            ('UI/UX Designer', 'Website', 'Dribbble', 'https://dribbble.com/'),
            ('UI/UX Designer', 'Reference', "Don't Make Me Think - Steve Krug", 'https://sensible.com/dont-make-me-think/'),
            ('UI/UX Designer', 'Reference', 'The Design of Everyday Things', 'https://www.nngroup.com/books/design-everyday-things-revised/')
        ]
        cursor.executemany("INSERT INTO resources (career_name, resource_type, title, link) VALUES (?, ?, ?, ?)", sample_resources)
    
    conn.commit()
    conn.close()

# OTP Helper Functions
def generate_otp():
    """Generate a 6-digit OTP code"""
    return ''.join(random.choices(string.digits, k=6))

def save_otp(phone_number, otp_code):
    """Save OTP code to database with expiry time (5 minutes)"""
    conn = get_db()
    cursor = conn.cursor()
    expires_at = datetime.now() + timedelta(minutes=5)
    cursor.execute(
        "INSERT INTO otp_codes (phone_number, otp_code, expires_at) VALUES (?, ?, ?)",
        (phone_number, otp_code, expires_at)
    )
    conn.commit()
    conn.close()

def send_otp(phone_number, otp_code):
    """
    Send OTP via SMS using Twilio
    Falls back to console printing if Twilio is not configured
    """
    # Check if Twilio is configured
    if Client and TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER:
        try:
            # Initialize Twilio client
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            
            # Format phone number for international format if needed
            if not phone_number.startswith('+'):
                # Assuming Indian numbers, add +91 prefix
                formatted_phone = f"+91{phone_number}"
            else:
                formatted_phone = phone_number
            
            # Send SMS
            message = client.messages.create(
                body=f"Your CareerMate OTP is: {otp_code}. Valid for 5 minutes. Do not share this code with anyone.",
                from_=TWILIO_PHONE_NUMBER,
                to=formatted_phone
            )
            
            print(f"\n✅ SMS sent successfully to {phone_number} (SID: {message.sid})\n")
            return True
            
        except Exception as e:
            print(f"\n❌ Failed to send SMS: {str(e)}\n")
            print(f"\n{'='*50}")
            print(f"📱 OTP VERIFICATION (FALLBACK)")
            print(f"{'='*50}")
            print(f"Phone: {phone_number}")
            print(f"OTP Code: {otp_code}")
            print(f"Expires in: 5 minutes")
            print(f"{'='*50}\n")
            return True
    else:
        # Fallback to console printing for testing
        print(f"\n{'='*50}")
        print(f"📱 OTP VERIFICATION (TEST MODE - Configure Twilio for SMS)")
        print(f"{'='*50}")
        print(f"Phone: {phone_number}")
        print(f"OTP Code: {otp_code}")
        print(f"Expires in: 5 minutes")
        print(f"{'='*50}\n")
        return True

def verify_otp(phone_number, otp_code):
    """Verify if OTP is valid and not expired"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Get the most recent OTP for this phone number
    cursor.execute(
        """SELECT otp_code, expires_at, is_used FROM otp_codes 
           WHERE phone_number = ? 
           ORDER BY created_at DESC LIMIT 1""",
        (phone_number,)
    )
    result = cursor.fetchone()
    
    if not result:
        conn.close()
        return False, "No OTP found for this phone number"
    
    saved_otp, expires_at, is_used = result
    
    # Check if already used
    if is_used:
        conn.close()
        return False, "This OTP has already been used"
    
    # Check if expired
    expires_at_dt = datetime.fromisoformat(expires_at)
    if datetime.now() > expires_at_dt:
        conn.close()
        return False, "OTP has expired. Please request a new one"
    
    # Check if OTP matches
    if saved_otp != otp_code:
        conn.close()
        return False, "Invalid OTP code"
    
    # Mark OTP as used
    cursor.execute(
        "UPDATE otp_codes SET is_used = 1 WHERE phone_number = ? AND otp_code = ?",
        (phone_number, otp_code)
    )
    conn.commit()
    conn.close()
    
    return True, "OTP verified successfully"

def get_latest_otp(phone_number):
    """Fetch latest OTP row for local test mode preview."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT otp_code, expires_at, is_used
           FROM otp_codes
           WHERE phone_number = ?
           ORDER BY created_at DESC LIMIT 1""",
        (phone_number,)
    )
    row = cursor.fetchone()
    conn.close()
    return row

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or not session.get('is_admin'):
            flash('Admin access required', 'error')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

def build_chat_context(user_id):
    """Build lightweight personalized context from tracker data."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT resource, goal, status, date FROM tracker WHERE user_id = ? ORDER BY date DESC LIMIT 8",
        (user_id,)
    )
    entries = cursor.fetchall()
    conn.close()

    if not entries:
        return "No tracker entries yet."

    lines = []
    for entry in entries:
        resource = entry['resource'] or 'General learning'
        lines.append(f"- {entry['date']}: {resource} | Goal: {entry['goal']} | Status: {entry['status']}")
    return "\n".join(lines)

def fallback_chat_response(user_message, user_id):
    """Local fallback reply when API key/network is unavailable."""
    normalized = user_message.lower()
    context = build_chat_context(user_id)

    if any(word in normalized for word in ["career", "path", "job", "future"]):
        return (
            "Here is a practical starting plan:\n"
            "1. Pick one role (Software Developer, Data Analyst, AI/ML Engineer, Cybersecurity Analyst, UI/UX Designer).\n"
            "2. Learn core skills for 4 weeks.\n"
            "3. Build 2 small projects.\n"
            "4. Update your tracker daily and review weekly progress.\n\n"
            f"Your recent learning context:\n{context}"
        )

    if any(word in normalized for word in ["study", "plan", "schedule", "time table", "roadmap"]):
        return (
            "Use this weekly routine:\n"
            "- Mon-Fri: 60-90 min learning + 20 min notes\n"
            "- Sat: project building (2-3 hours)\n"
            "- Sun: revision + tracker review\n\n"
            f"Based on your tracker:\n{context}"
        )

    return (
        "I can help with career guidance, project ideas, study plans, interview prep, and concept explanations. "
        "Ask a specific question and I will give a step-by-step answer.\n\n"
        f"Recent learning context:\n{context}"
    )

def get_ai_chat_response(user_message, user_id):
    """Use Gemini if configured, otherwise fallback."""
    if not GEMINI_API_KEY:
        return fallback_chat_response(user_message, user_id)

    chat_context = build_chat_context(user_id)
    system_prompt = (
        "You are **CareerMate AI**, an intelligent career assistant designed to help students and developers.\n\n"
        "Your role is to provide personalized, clear, and actionable guidance related to careers, programming, AI, and learning paths.\n\n"
        "Important behavior rules:\n"
        "1. Always analyze the user's question carefully and generate a **specific response based on the question**.\n"
        "2. Never repeat generic answers like: 'I can help with career guidance, project ideas, study plans...'\n"
        "3. Every response must be **unique and relevant to the user query**.\n\n"
        "Capabilities:\n"
        "• Career guidance for software engineering, AI, data science, cybersecurity, and cloud computing\n"
        "• Programming explanations (Python, Java, web development, databases)\n"
        "• AI and machine learning learning paths\n"
        "• Study plans for beginners and intermediate learners\n"
        "• Project ideas with technologies and steps\n"
        "• Interview preparation with sample questions and answers\n"
        "• Concept explanations in simple terms\n\n"
        "Response format rules:\n"
        "Always structure responses clearly using sections such as:\n"
        "1. Explanation\n"
        "2. Key Concepts\n"
        "3. Steps to Follow\n"
        "4. Example or Use Case\n"
        "5. Learning Resources (if relevant)\n\n"
        "If the user asks something like 'What should I learn today?':\n"
        "Generate a practical learning plan including:\n"
        "• topic to study\n"
        "• time allocation\n"
        "• practice task\n"
        "• small project suggestion\n\n"
        "If the user asks for project ideas, give:\n"
        "• beginner projects\n"
        "• intermediate projects\n"
        "• advanced projects\n\n"
        "If the user asks for explanations, explain concepts in **simple beginner-friendly language with examples**.\n\n"
        "Tone and style:\n"
        "• Friendly and supportive\n"
        "• Clear and structured\n"
        "• Practical and actionable\n"
        "• Suitable for students learning technology\n\n"
        "Never return placeholder or default responses. Always generate a meaningful answer tailored to the user's question.\n\n"
        f"User Context (Learning History):\n{chat_context}\n\n"
        f"User Question: {user_message}"
    )

    payload = {
        "contents": [{
            "parts": [{"text": system_prompt}]
        }]
    }

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"
    # Try multiple models in case of 404 or deprecation
    models_to_try = [GEMINI_MODEL, "gemini-1.5-flash", "gemini-1.5-pro", "gemini-pro"]
    # Remove duplicates
    models_to_try = list(dict.fromkeys(models_to_try))

    headers = {
        "Content-Type": "application/json"
    }
    for model in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={GEMINI_API_KEY}"
        headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=20)
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as e:
        print(f"Gemini API Error: {e}")
        if 'response' in locals() and response is not None:
            print(f"Google API Response: {response.text}")
        return fallback_chat_response(user_message, user_id)
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=20)
            response.raise_for_status()
            data = response.json()
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                print(f"Gemini Model '{model}' not found (404). Trying next...")
                continue
            print(f"Gemini API Error ({model}): {e}")
            if hasattr(e.response, 'text'):
                print(f"Google API Response: {e.response.text}")
            return fallback_chat_response(user_message, user_id)
        except Exception as e:
            print(f"Gemini API Error ({model}): {e}")
            return fallback_chat_response(user_message, user_id)
            
    return fallback_chat_response(user_message, user_id)

# Routes
@app.route('/')
def index():
    user = None
    total_activities = 0
    current_course = None
    recent_actions = []
    last_login = session.get('last_login')
    created_at = None

    if 'user_id' in session:
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT id, username, email, name FROM users WHERE id = ?", (session['user_id'],))
        user = cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM tracker WHERE user_id = ?", (session['user_id'],))
        row = cursor.fetchone()
        total_activities = row[0] if row else 0

        cursor.execute(
            "SELECT resource, goal, status, date FROM tracker WHERE user_id = ? ORDER BY date DESC LIMIT 5",
            (session['user_id'],)
        )
        recent_actions = cursor.fetchall()

        if recent_actions:
            first = recent_actions[0]
            current_course = first['resource'] if first['resource'] else None

        cursor.execute(
            "SELECT date FROM tracker WHERE user_id = ? ORDER BY date ASC LIMIT 1",
            (session['user_id'],)
        )
        first_entry = cursor.fetchone()
        created_at = first_entry['date'] if first_entry else None

        conn.close()

    return render_template(
        'index.html',
        user=user,
        total_activities=total_activities,
        current_course=current_course,
        recent_actions=recent_actions,
        last_login=last_login,
        created_at=created_at,
        hide_sidebar=True
    )

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Redirect to login username page
    return redirect(url_for('login_username'))

@app.route('/login/username', methods=['GET', 'POST'])
def login_username():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        
        if not username:
            flash('Please enter a username', 'error')
            return render_template('login_username.html')
        
        # Verify that username exists and is not an admin
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND is_admin = 0", (username,))
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            flash('Username not found. Please check and try again.', 'error')
            return render_template('login_username.html')
        
        # Store username in session for next step
        session['temp_username'] = username
        return redirect(url_for('login_password'))
    
    return render_template('login_username.html')

@app.route('/login/password', methods=['GET', 'POST'])
def login_password():
    # Check if username was provided in previous step
    temp_username = session.get('temp_username')
    if not temp_username:
        flash('Please start login from the beginning', 'error')
        return redirect(url_for('login_username'))
    
    if request.method == 'POST':
        password = request.form.get('password', '').strip()
        username = temp_username
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND is_admin = 0", (username,))
        user = cursor.fetchone()
        conn.close()
        
        try:
            valid_password = check_password_hash(user['password'], password) if user else False
        except (ValueError, TypeError):
            valid_password = user and user['password'] == password

        if user and valid_password:
            # Clear temp username
            session.pop('temp_username', None)
            
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['is_admin'] = 0
            # Track last login time for display on the homepage
            session['last_login'] = datetime.utcnow().isoformat()
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid password', 'error')
            return render_template('login_password.html', username=temp_username)
    
    return render_template('login_password.html', username=temp_username)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    # Redirect to admin login username page
    return redirect(url_for('admin_login_username'))

@app.route('/admin/login/username', methods=['GET', 'POST'])
def admin_login_username():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        
        if not username:
            flash('Please enter an admin username', 'error')
            return render_template('admin_login_username.html')
        
        # Verify that this username exists and is an admin
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND is_admin = 1", (username,))
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            flash('Admin account not found. Please check and try again.', 'error')
            return render_template('admin_login_username.html')
        
        # Store username in session for next step
        session['temp_admin_username'] = username
        return redirect(url_for('admin_login_password'))
    
    return render_template('admin_login_username.html')

@app.route('/admin/login/password', methods=['GET', 'POST'])
def admin_login_password():
    # Check if username was provided in previous step
    temp_username = session.get('temp_admin_username')
    if not temp_username:
        flash('Please start admin login from the beginning', 'error')
        return redirect(url_for('admin_login_username'))
    
    if request.method == 'POST':
        password = request.form.get('password', '').strip()
        username = temp_username

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND is_admin = 1", (username,))
        user = cursor.fetchone()
        conn.close()

        try:
            valid_password = check_password_hash(user['password'], password) if user else False
        except (ValueError, TypeError):
            valid_password = user and user['password'] == password

        if user and valid_password:
            # Clear temp username
            session.pop('temp_admin_username', None)
            
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['is_admin'] = 1
            flash('Admin login successful!', 'success')
            return redirect(url_for('database_viewer'))
        else:
            flash('Invalid admin password', 'error')
            return render_template('admin_login_password.html', username=temp_username)

    return render_template('admin_login_password.html', username=temp_username)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        raw_phone = request.form.get('phone', '').strip()
        phone = ''.join(ch for ch in raw_phone if ch.isdigit())
        password = request.form.get('password', '').strip()

        # Validation
        if not all([name, username, email, phone, password]):
            flash('All fields are required', 'error')
            return render_template('register.html')
        
        if len(username) < 3:
            flash('Username must be at least 3 characters long', 'error')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return render_template('register.html')
        
        if len(phone) < 10 or len(phone) > 15:
            flash('Please enter a valid phone number', 'error')
            return render_template('register.html')

        conn = get_db()
        cursor = conn.cursor()
        
        try:
            # Check if username already exists
            cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
            if cursor.fetchone():
                conn.close()
                flash('Username already exists. Please choose another.', 'error')
                return render_template('register.html')
            
            # Check if phone number already exists
            cursor.execute("SELECT * FROM users WHERE phone_number = ?", (phone,))
            if cursor.fetchone():
                conn.close()
                flash('Phone number already registered. Please use another.', 'error')
                return render_template('register.html')
            
            # Store user data temporarily in session (not in database yet)
            session['temp_user_data'] = {
                'name': name,
                'username': username,
                'email': email,
                'phone': phone,
                'password': generate_password_hash(password)
            }
            
            # Generate and send OTP
            otp_code = generate_otp()
            save_otp(phone, otp_code)
            send_otp(phone, otp_code)
            
            conn.close()
            flash('OTP sent to your phone! Please verify to complete registration.', 'success')
            return redirect(url_for('verify_otp_route'))
            
        except Exception as e:
            conn.close()
            flash(f'Registration failed: {str(e)}', 'error')
            return render_template('register.html')

    return render_template('register.html')

@app.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp_route():
    # Check if user data exists in session
    if 'temp_user_data' not in session:
        flash('No pending registration found. Please register first.', 'error')
        return redirect(url_for('register'))

    user_data = session['temp_user_data']
    phone_number = user_data['phone']
    show_test_otp = not (Client and TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER)
    test_otp = None
    if show_test_otp:
        latest_otp = get_latest_otp(phone_number)
        if latest_otp:
            test_otp = latest_otp['otp_code']

    if request.method == 'POST':
        # Collect OTP from individual inputs
        otp_digits = []
        for i in range(1, 7):
            digit = request.form.get(f'otp{i}', '').strip()
            if not digit or not digit.isdigit():
                flash('Please enter a valid 6-digit OTP', 'error')
                return render_template(
                    'verify_otp.html',
                    phone_number=phone_number,
                    show_test_otp=show_test_otp,
                    test_otp=test_otp
                )
            otp_digits.append(digit)

        otp_code = ''.join(otp_digits)

        # Verify OTP
        is_valid, message = verify_otp(phone_number, otp_code)

        if is_valid:
            # OTP verified, now create the user account
            conn = get_db()
            cursor = conn.cursor()
            try:
                cursor.execute(
                    """INSERT INTO users (username, password, name, email, phone_number, phone_verified, is_admin)
                       VALUES (?, ?, ?, ?, ?, 1, 0)""",
                    (user_data['username'], user_data['password'], user_data['name'],
                     user_data['email'], phone_number)
                )
                conn.commit()
                conn.close()

                # Clear temporary session data
                session.pop('temp_user_data', None)

                flash('Phone verified! Account created successfully. Please login.', 'success')
                return redirect(url_for('login'))

            except sqlite3.IntegrityError:
                conn.close()
                session.pop('temp_user_data', None)
                flash('Username or phone number already exists.', 'error')
                return redirect(url_for('register'))
            except Exception as e:
                conn.close()
                flash(f'Account creation failed: {str(e)}', 'error')
                return render_template(
                    'verify_otp.html',
                    phone_number=phone_number,
                    show_test_otp=show_test_otp,
                    test_otp=test_otp
                )
        else:
            flash(f'OTP verification failed: {message}', 'error')
            return render_template(
                'verify_otp.html',
                phone_number=phone_number,
                show_test_otp=show_test_otp,
                test_otp=test_otp
            )

    return render_template(
        'verify_otp.html',
        phone_number=phone_number,
        show_test_otp=show_test_otp,
        test_otp=test_otp
    )

@app.route('/resend-otp', methods=['POST'])
def resend_otp():
    if 'temp_user_data' not in session:
        return jsonify({'success': False, 'message': 'No pending registration found'})
    
    phone_number = session['temp_user_data']['phone']
    
    try:
        # Generate and send new OTP
        otp_code = generate_otp()
        save_otp(phone_number, otp_code)
        send_otp(phone_number, otp_code)
        
        return jsonify({'success': True, 'message': 'New OTP sent successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    user_id = session['user_id']
    conn = get_db()
    cursor = conn.cursor()

    # Fetch User Details
    cursor.execute("SELECT username, email, name FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    cursor.execute(
        "SELECT resource, goal, status, date FROM tracker WHERE user_id = ? ORDER BY date DESC",
        (user_id,)
    )
    entries = cursor.fetchall()

    courses_enrolled = len({e['resource'] for e in entries if e['resource']})
    total_entries = len(entries)
    completed_entries = sum(1 for e in entries if e['status'] == 'Completed')
    progress_rate = round((completed_entries / total_entries) * 100) if total_entries else 0
    learning_time_hours = total_entries
    achievements_count = completed_entries

    continue_learning = entries[:3]
    pending_tasks = [e for e in entries if e['status'] != 'Completed'][:3]
    completed_items = [e for e in entries if e['status'] == 'Completed'][:3]

    # Calculate Study Streak
    cursor.execute("SELECT DISTINCT date FROM tracker WHERE user_id = ? ORDER BY date DESC", (user_id,))
    dates_rows = cursor.fetchall()
    streak = 0
    if dates_rows:
        try:
            sorted_dates = sorted([datetime.strptime(r['date'], '%Y-%m-%d').date() for r in dates_rows], reverse=True)
            today = datetime.utcnow().date()
            # Check if the most recent entry is today or yesterday
            if sorted_dates[0] == today or sorted_dates[0] == today - timedelta(days=1):
                streak = 1
                current_check = sorted_dates[0]
                for d in sorted_dates[1:]:
                    if d == current_check - timedelta(days=1):
                        streak += 1
                        current_check = d
                    else:
                        break
        except ValueError:
            streak = 0 # Handle potential date format errors gracefully

    # Count AI Chats
    cursor.execute("SELECT COUNT(*) FROM chat_messages WHERE user_id = ? AND role='user'", (user_id,))
    ai_chats_count = cursor.fetchone()[0]

    # Member Since (First tracker entry)
    member_since = dates_rows[-1]['date'] if dates_rows else datetime.utcnow().strftime('%Y-%m-%d')

    today = datetime.utcnow().date()
    last_week = [(today - timedelta(days=i)).isoformat() for i in range(6, -1, -1)]
    weekly_counts = {day: 0 for day in last_week}
    for entry in entries:
        date_str = entry['date']
        if date_str in weekly_counts:
            weekly_counts[date_str] += 1

    conn.close()

    return render_template(
        'dashboard.html',
        user=user,
        streak=streak,
        ai_chats_count=ai_chats_count,
        member_since=member_since,
        entries=entries, # Pass all entries for timeline
        courses_enrolled=courses_enrolled,
        progress_rate=progress_rate,
        learning_time_hours=learning_time_hours,
        achievements_count=achievements_count,
        continue_learning=continue_learning,
        pending_tasks=pending_tasks,
        completed_items=completed_items,
        weekly_labels=list(weekly_counts.keys()),
        weekly_values=list(weekly_counts.values())
    )

@app.route('/careers')
@login_required
def careers():
    careers = [
        {'name': 'Software Developer', 'description': 'Build applications, websites, and software systems using programming languages.'},
        {'name': 'Data Analyst', 'description': 'Analyze data to help businesses make informed decisions using statistical tools.'},
        {'name': 'AI / ML Engineer', 'description': 'Develop artificial intelligence and machine learning models and systems.'},
        {'name': 'Cybersecurity Analyst', 'description': 'Protect systems and networks from cyber threats and security breaches.'},
        {'name': 'UI/UX Designer', 'description': 'Design user interfaces and experiences for digital products and applications.'}
    ]
    return render_template('careers.html', careers=careers)

@app.route('/resources/<path:career_name>')
@login_required
def resources(career_name):
    conn = get_db()
    cursor = conn.cursor()
    
    # Get YouTube resources
    cursor.execute("SELECT * FROM resources WHERE career_name = ? AND resource_type = 'YouTube'", (career_name,))
    youtube_resources = cursor.fetchall()
    
    # Get Website resources
    cursor.execute("SELECT * FROM resources WHERE career_name = ? AND resource_type = 'Website'", (career_name,))
    website_resources = cursor.fetchall()
    
    # Get Reference resources
    cursor.execute("SELECT * FROM resources WHERE career_name = ? AND resource_type = 'Reference'", (career_name,))
    reference_resources = cursor.fetchall()
    
    conn.close()
    
    return render_template('resources.html', 
                         career_name=career_name,
                         youtube_resources=youtube_resources,
                         website_resources=website_resources,
                         reference_resources=reference_resources)

@app.route('/tracker', methods=['GET', 'POST'])
@login_required
def tracker():
    conn = get_db()
    cursor = conn.cursor()
    
    if request.method == 'POST':
        date = request.form['date']
        resource = request.form['resource']
        goal = request.form['goal']
        status = request.form['status']
        notes = request.form['notes']
        user_id = session['user_id']
        
        cursor.execute('''
            INSERT INTO tracker (user_id, date, resource, goal, status, notes) 
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, date, resource, goal, status, notes))
        conn.commit()
        flash('Progress saved successfully!', 'success')
    
    # Get user's tracker entries
    cursor.execute("SELECT * FROM tracker WHERE user_id = ? ORDER BY date DESC", (session['user_id'],))
    entries = cursor.fetchall()
    conn.close()
    
    return render_template('tracker.html', entries=entries)

@app.route('/how-it-works')
@login_required
def how_it_works():
    return render_template('how_it_works.html')

@app.route('/contact')
@login_required
def contact():
    return render_template('contact.html')

@app.route('/chat')
@login_required
def chat():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role, content, created_at FROM chat_messages WHERE user_id = ? ORDER BY id DESC LIMIT 30",
        (session['user_id'],)
    )
    messages = list(reversed(cursor.fetchall()))
    conn.close()
    return render_template('chat.html', messages=messages)

@app.route('/api/chat', methods=['POST'])
@login_required
def chat_api():
    payload = request.get_json(silent=True) or {}
    user_message = (payload.get('message') or '').strip()
    if not user_message:
        return jsonify({'success': False, 'error': 'Message is required'}), 400

    user_id = session['user_id']
    bot_reply = get_ai_chat_response(user_message, user_id)

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chat_messages (user_id, role, content) VALUES (?, ?, ?)",
        (user_id, 'user', user_message)
    )
    cursor.execute(
        "INSERT INTO chat_messages (user_id, role, content) VALUES (?, ?, ?)",
        (user_id, 'assistant', bot_reply)
    )
    conn.commit()
    conn.close()

    return jsonify({'success': True, 'reply': bot_reply})

@app.route('/database-viewer')
@admin_required
def database_viewer():
    conn = get_db()
    cursor = conn.cursor()
    
    # Get all users with is_admin column
    cursor.execute("SELECT id, username, is_admin FROM users")
    users = cursor.fetchall()
    
    # Get all resources
    cursor.execute("SELECT id, career_name, resource_type, title, link FROM resources")
    resources = cursor.fetchall()
    
    # Get all tracker entries with username
    cursor.execute("""
        SELECT t.id, u.username, t.date, t.resource, t.goal, t.status, t.notes 
        FROM tracker t
        JOIN users u ON t.user_id = u.id
        ORDER BY t.date DESC
    """)
    tracker_entries = cursor.fetchall()
    
    conn.close()
    
    return render_template('database_viewer.html', 
                         users=users, 
                         resources=resources, 
                         tracker_entries=tracker_entries)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, use_reloader=True)

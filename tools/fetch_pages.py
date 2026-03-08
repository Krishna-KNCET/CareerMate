
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app, init_db

# Ensure DB exists
init_db()

with app.test_client() as client:
    # Check for an existing user in the database and simulate login if present
    import sqlite3
    db_path = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')), 'database.db')
    user_found = None
    if os.path.exists(db_path):
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            cur.execute("SELECT id, username FROM users LIMIT 1")
            user_found = cur.fetchone()
        except Exception:
            user_found = None
        finally:
            con.close()

    if user_found:
        uid, uname = user_found
        with client.session_transaction() as sess:
            sess['user_id'] = uid
            sess['username'] = uname
            sess['is_admin'] = 0
            sess['last_login'] = '2026-01-25T07:00:00'
    else:
        print('No users found in database; testing anonymous home view')

    # Fetch home (logged in if user exists)
    resp = client.get('/')
    with open('test_index.html', 'w', encoding='utf8') as f:
        f.write(resp.get_data(as_text=True))
    print('Wrote test_index.html; length:', len(resp.get_data(as_text=True)))

    # Fetch dashboard
    resp2 = client.get('/dashboard')
    with open('test_dashboard.html', 'w', encoding='utf8') as f:
        f.write(resp2.get_data(as_text=True))
    print('Wrote test_dashboard.html; status_code:', resp2.status_code)

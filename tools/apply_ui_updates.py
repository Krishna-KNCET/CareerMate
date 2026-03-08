"""Apply UI updates by writing the updated templates to disk.
Run from the repository root:

    python tools/apply_ui_updates.py

This will overwrite the three target files with the updated content.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

files = {
    'templates/index.html': r"""
{% extends 'base.html' %}

{% block title %}CareerMate - Home{% endblock %}
{% block styles %}
<link rel="stylesheet" href="{{ url_for('static', filename='css/home.css') }}">
{% endblock %}

{% block content %}
    <!-- Navigation Header -->
    <header class="homepage-header">
        <div class="header-container">
            <div class="header-logo">
                <span class="logo-icon">🎓</span>
                <span class="logo-text">CareerMate</span>
            </div>
            <nav class="header-nav">
                <a href="#features" class="header-link">Features</a>
                <a href="{{ url_for('contact') }}" class="header-link">Contact</a>
            </nav>
        </div>
    </header>

    <!-- Main Content -->
    <main class="homepage-main">
        <div class="homepage-container">
            {% if user %}
            <section class="welcome-section logged-in">
                <h1 class="welcome-title">Welcome back, {{ user['name'] or user['username'] }}!</h1>
                <p class="welcome-subtitle">{{ user['email'] or 'Email not provided' }}</p>
            </section>

            <section class="profile-section">
                <div class="profile-card">
                    <h2 class="profile-title">Account</h2>
                    <div class="profile-row"><strong>Name:</strong> {{ user['name'] or user['username'] }}</div>
                    <div class="profile-row"><strong>Username:</strong> {{ user['username'] }}</div>
                    <div class="profile-row"><strong>Email:</strong> {{ user['email'] or 'Not provided' }}</div>
                    <div class="profile-row"><strong>Last login:</strong> {{ last_login or 'Not tracked' }}</div>
                    <div class="profile-row"><strong>Member since:</strong> {{ created_at or 'Not available' }}</div>
                </div>
            </section>

            <section class="activity-summary">
                <div class="section-header">
                    <h2>Activity Summary</h2>
                    <a href="{{ url_for('tracker') }}" class="view-all">Open tracker →</a>
                </div>

                {% if total_activities and total_activities > 0 %}
                <div class="summary-text">You have logged {{ total_activities }} {{ 'activity' if total_activities == 1 else 'activities' }}.</div>
                <div class="actions-list">
                    {% for action in recent_actions %}
                    <div class="action-card">
                        <div class="action-title">{{ action.goal }}</div>
                        <div class="action-meta">{{ action.resource or 'Resource not specified' }} • {{ action.status }}</div>
                        <div class="action-date">{{ action.date }}</div>
                    </div>
                    {% endfor %}
                </div>
                {% else %}
                <div class="empty-state">
                    <span class="empty-icon">📝</span>
                    <p>No activity yet. Start learning to see progress here.</p>
                </div>
                {% endif %}
            </section>
            {% else %}
            
            <!-- Welcome Section -->
            <section class="welcome-section">
                <h1 class="welcome-title">Welcome to CareerMate</h1>
                <p class="welcome-subtitle">Your Personalized Career Guidance</p>
                <p class="welcome-subtitle">& Development Platform</p>
            </section>

            <!-- Features Grid -->
            <section class="features-grid" id="features">
                <div class="feature-card">
                    <div class="feature-icon">🎯</div>
                    <div class="feature-title">Career</div>
                    <div class="feature-subtitle">Paths</div>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">📚</div>
                    <div class="feature-title">Resour</div>
                    <div class="feature-subtitle">ces</div>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">📊</div>
                    <div class="feature-title">Prog.</div>
                    <div class="feature-subtitle">Tracker</div>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">💡</div>
                    <div class="feature-title">Expert</div>
                    <div class="feature-subtitle">Guidance</div>
                </div>
            </section>

            <!-- Action Buttons -->
            <section class="action-section">
                <a href="{{ url_for('login') }}" class="action-button student-login">
                    <div class="action-icon">👤</div>
                    <div class="action-content">
                        <div class="action-title">Student Login</div>
                        <div class="action-description">Access your dashboard</div>
                    </div>
                </a>

                <a href="{{ url_for('admin_login') }}" class="action-button admin-panel">
                    <div class="action-icon">🔐</div>
                    <div class="action-content">
                        <div class="action-title">Admin Panel</div>
                        <div class="action-description">Management & Database</div>
                    </div>
                </a>

                <a href="{{ url_for('register') }}" class="action-button create-account">
                    <div class="action-icon">✨</div>
                    <div class="action-content">
                        <div class="action-title">Create Account</div>
                        <div class="action-description">New to CareerMate? Join now!</div>
                    </div>
                </a>
            </section>
            {% endif %}

        </div>
    </main>

{% endblock %}
""",

    'templates/dashboard.html': r"""
{% extends 'base.html' %}

{% block title %}Dashboard - CareerMate{% endblock %}
{% block styles %}
<link rel="stylesheet" href="{{ url_for('static', filename='css/dashboard.css') }}">
{% endblock %}

{% block content %}
<div class="dashboard-wrapper">
    <!-- Welcome Header -->
    <div class="dashboard-header">
        <div class="welcome-message">
            <h1 class="gradient-text">Welcome back, {{ username }}! 👋</h1>
            <p class="subtitle">Continue your learning journey and achieve your career goals</p>
        </div>
        <div class="header-actions">
            <div class="search-box">
                <input type="text" placeholder="Search courses, careers..." class="search-input">
                <span class="search-icon">🔍</span>
            </div>
        </div>
    </div>

    <!-- Stats Overview -->
    <div class="stats-grid">
        <div class="stat-card stat-primary">
            <div class="stat-icon">📚</div>
            <div class="stat-content">
                    <h3 class="stat-number">{{ courses_enrolled or 0 }}</h3>
                <p class="stat-label">Courses Enrolled</p>
            </div>
            <div class="stat-trend">
                    <span class="trend-up">Distinct resources logged</span>
            </div>
        </div>
        
        <div class="stat-card stat-success">
            <div class="stat-icon">🎯</div>
            <div class="stat-content">
                    <h3 class="stat-number">{{ progress_rate or 0 }}%</h3>
                <p class="stat-label">Progress Rate</p>
            </div>
            <div class="stat-trend">
                    <span class="trend-up">Completed / total entries</span>
            </div>
        </div>
        
        <div class="stat-card stat-warning">
            <div class="stat-icon">⏱️</div>
            <div class="stat-content">
                    <h3 class="stat-number">{{ learning_time_hours or 0 }}</h3>
                <p class="stat-label">Sessions Logged</p>
            </div>
            <div class="stat-trend">
                    <span class="trend-up">Count of tracker entries</span>
            </div>
        </div>
        
        <div class="stat-card stat-info">
            <div class="stat-icon">🏆</div>
            <div class="stat-content">
                    <h3 class="stat-number">{{ achievements_count or 0 }}</h3>
                <p class="stat-label">Completed Items</p>
            </div>
            <div class="stat-trend">
                    <span class="trend-neutral">Completed logs</span>
            </div>
        </div>
    </div>

    <!-- Main Content Grid -->
    <div class="dashboard-grid">
        <!-- Left Column -->
        <div class="dashboard-left">
            <!-- Continue Learning -->
            <div class="section-card">
                <div class="section-header">
                    <h2>🚀 Continue Learning</h2>
                    <a href="{{ url_for('tracker') }}" class="view-all">View Tracker →</a>
                </div>
                <div class="course-list">
                    {% if continue_learning %}
                        {% for item in continue_learning %}
                        <div class="course-item">
                            <div class="course-thumbnail" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                                <span class="course-icon">📖</span>
                            </div>
                            <div class="course-details">
                                <h4>{{ item.resource or 'Resource not specified' }}</h4>
                                <p class="course-meta">{{ item.goal }} • {{ item.status }}</p>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: {{ 100 if item.status == 'Completed' else 45 }}%;"></div>
                                </div>
                                <p class="course-meta">{{ item.date }}</p>
                            </div>
                            <a class="btn-continue" href="{{ url_for('tracker') }}">Update</a>
                        </div>
                        {% endfor %}
                    {% else %}
                        <div class="empty-state">
                            <span class="empty-icon">📝</span>
                            <p>No learning logs yet. Add your first entry in the tracker.</p>
                        </div>
                    {% endif %}
                </div>
            </div>

            <!-- Quick Actions -->
            <div class="section-card">
                <div class="section-header">
                    <h2>⚡ Quick Actions</h2>
                </div>
                <div class="action-grid">
                    <a href="{{ url_for('careers') }}" class="action-card">
                        <div class="action-icon" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">🎯</div>
                        <div class="action-content">
                            <h4>Explore Careers</h4>
                            <p>Discover paths</p>
                        </div>
                    </a>
                    
                    <a href="{{ url_for('tracker') }}" class="action-card">
                        <div class="action-icon" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">📊</div>
                        <div class="action-content">
                            <h4>Track Progress</h4>
                            <p>View analytics</p>
                        </div>
                    </a>
                    
                    <a href="{{ url_for('how_it_works') }}" class="action-card">
                        <div class="action-icon" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">💡</div>
                        <div class="action-content">
                            <h4>Get Help</h4>
                            <p>Learn more</p>
                        </div>
                    </a>
                    
                    <a href="{{ url_for('contact') }}" class="action-card">
                        <div class="action-icon" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">💬</div>
                        <div class="action-content">
                            <h4>Contact Us</h4>
                            <p>Get support</p>
                        </div>
                    </a>
                </div>
            </div>
        </div>

        <!-- Right Column -->
        <div class="dashboard-right">
            <!-- Weekly Activity -->
            <div class="section-card">
                <div class="section-header">
                    <h2>📈 Weekly Activity</h2>
                </div>
                <div class="activity-chart">
                    <canvas id="activityChart"></canvas>
                </div>
            </div>

            <!-- Upcoming Tasks -->
            <div class="section-card">
                <div class="section-header">
                    <h2>✅ Today's Tasks</h2>
                    <span class="badge">{{ pending_tasks|length }} pending</span>
                </div>

                <div class="task-list">
                    {% if pending_tasks %}
                        {% for task in pending_tasks %}
                        <div class="task-item">
                            <input type="checkbox" id="task{{ loop.index }}" class="task-checkbox">
                            <label for="task{{ loop.index }}" class="task-label">
                                <span class="task-title">{{ task.goal }}</span>
                                <span class="task-time">{{ task.status }} • {{ task.date }}</span>
                            </label>
                        </div>
                        {% endfor %}
                    {% else %}
                        <div class="empty-state">
                            <span class="empty-icon">✅</span>
                            <p>No pending tasks. Great job!</p>
                        </div>
                    {% endif %}
                </div>

                <a class="btn-add-task" href="{{ url_for('tracker') }}">+ Add New Task</a>

                <div class="section-header" style="margin-top:18px;">
                    <h2>🏆 Recent Achievements</h2>
                </div>
                <div class="achievement-list">
                    {% if completed_items %}
                        {% for achievement in completed_items %}
                        <div class="achievement-item">
                            <div class="achievement-badge">🏅</div>
                            <div class="achievement-details">
                                <h4>{{ achievement.goal }}</h4>
                                <p>{{ achievement.resource or 'Resource' }} • {{ achievement.date }}</p>
                            </div>
                        </div>
                        {% endfor %}
                    {% else %}
                        <div class="empty-state">
                            <span class="empty-icon">🏆</span>
                            <p>No completed milestones yet. Finish a task to see it here.</p>
                        </div>
                    {% endif %}
                </div>

<script>
    // Simple bar chart for weekly activity
    const canvas = document.getElementById('activityChart');
    if (canvas) {
        const ctx = canvas.getContext('2d');
        const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
    const canvas = document.getElementById('activityChart');
    if (canvas) {
        const ctx = canvas.getContext('2d');
        const labels = {{ weekly_labels|tojson }};
        const values = {{ weekly_values|tojson }};
        const maxVal = Math.max(...values, 1);

        canvas.width = canvas.offsetWidth;
        canvas.height = canvas.offsetHeight;

        const barWidth = canvas.width / (labels.length * 2);
        const spacing = barWidth;

        values.forEach((val, index) => {
            const barHeight = (val / maxVal) * (canvas.height - 40);
            const x = (index * (barWidth + spacing)) + spacing;
            const y = canvas.height - barHeight - 20;

            const gradient = ctx.createLinearGradient(0, 0, 0, canvas.height);
            gradient.addColorStop(0, '#6c63ff');
            gradient.addColorStop(1, '#4e54c8');
            
            ctx.fillStyle = gradient;
            ctx.fillRect(x, y, barWidth, barHeight);

            ctx.fillStyle = '#94a3b8';
            ctx.font = '12px Inter, sans-serif';
            ctx.textAlign = 'center';
            ctx.fillText(labels[index].slice(5), x + barWidth/2, canvas.height - 5);
        });
    }
</script>
{% endblock %}
""",

    'tools/fetch_pages.py': r"""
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
"""
}


def main():
    for rel, content in files.items():
        target = ROOT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, 'w', encoding='utf8') as f:
            f.write(content)
        print('Wrote', target)

if __name__ == '__main__':
    main()

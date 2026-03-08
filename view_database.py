import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

print("\n" + "="*120)
print("USERS TABLE")
print("="*120)
cursor.execute("SELECT id, username, is_admin FROM users")
users = cursor.fetchall()
if users:
    print(f"{'ID':<5} {'USERNAME':<40} {'ADMIN':<10}")
    print("-" * 120)
    for row in users:
        is_admin = "Yes" if (len(row) > 2 and row[2]) else "No"
        print(f"{row[0]:<5} {row[1]:<40} {is_admin:<10}")
else:
    print("No users yet.")

print("\n" + "="*120)
print("RESOURCES TABLE")
print("="*120)
cursor.execute("SELECT id, career_name, resource_type, title, link FROM resources")
resources = cursor.fetchall()
if resources:
    print(f"{'ID':<5} {'CAREER':<25} {'TYPE':<12} {'TITLE':<45}")
    print("-" * 120)
    for row in resources:
        title = row[3]
        print(f"{row[0]:<5} {row[1]:<25} {row[2]:<12} {title:<45}")
        print(f"      Link: {row[4]}")
        print()
else:
    print("No resources yet.")

print("\n" + "="*120)
print("TRACKER TABLE")
print("="*120)
cursor.execute("""
    SELECT t.id, u.username, t.date, t.resource, t.goal, t.status, t.notes
    FROM tracker t
    JOIN users u ON t.user_id = u.id
    ORDER BY t.date DESC
""")
trackers = cursor.fetchall()
if trackers:
    print(f"{'ID':<5} {'USER':<20} {'STATUS':<15}")
    print("-" * 120)
    for row in trackers:
        print(f"{row[0]:<5} {row[1]:<20} {row[5]:<15}")
else:
    print("No tracker entries yet.")

print("\n" + "="*120)
print("For full tracker details (Date, Resource, Goal, Notes), use the web interface:")
print("  → Login: http://127.0.0.1:5000/admin/login (admin/admin123)")
print("  → Click 'View Details' on any tracker entry to see complete information")
print("="*120 + "\n")

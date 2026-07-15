import sqlite3
from database import DB_NAME
from datetime import datetime

def show_today_report():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d")

    print(f"Inspection report {today} ---")

    c.execute("""
        SELECT s.name, s.department, a.entry_time, a.exit_time, a.status
        FROM attendance a
        JOIN students s ON a.student_id = s.id
        WHERE a.date = ?
        ORDER BY a.entry_time
    """, (today,))

    rows = c.fetchall()
    if not rows:
        print("Attendance was not taken today.")
    else:
        for name, dept, entry, exit_t, status in rows:
            print(f"{name} ({dept}) | Giris: {entry} | Cikis: {exit_t if exit_t else 'Icide'} | {status}")

    # Gelmeyenler
    print("those who did not come")
    c.execute("""
        SELECT name FROM students WHERE id NOT IN (SELECT student_id FROM attendance WHERE date = ?)
    """, (today,))
    absent = c.fetchall()
    for (name,) in absent:
        print(f"- {name}")

    conn.close()

if __name__ == "__main__":
    show_today_report()
import sqlite3
from datetime import datetime
from database import DB_NAME,init_db

def mark_attendance(rfid_uid):
    conn=sqlite3.connect(DB_NAME)
    c=conn.cursor()
    c.execute("SELECT id,name FROM students WHERE rfid_uid=?",(rfid_uid,))
    student=c.fetchone()
    if not student:
        print(f"error,Unknown RFID:{rfid_uid}")
        conn.close()
        return
    student_id,name=student
    now=datetime.now()
    today=now.strftime("%Y-%m-%d")
    time_now = now.strftime("%H:%M:%S")
    c.execute("SELECT id,entry_time FROM attendance WHERE student_id=? AND date=? AND exit_time IS NULL",(student_id,today))
    if existing:
        
        c.execute("UPDATE attendance SET exit_time =? WHERE id =?", (time_now, existing[0]))
        print(f"[EXIT] {name} - Cikis: {time_now}")
    else:
      
        c.execute("INSERT INTO attendance (student_id, entry_time, date, status) VALUES (?,?,?,?)", (student_id, time_now, today, "Present"))
        print(f"[ENTRY] {name} - Giris: {time_now}")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("RFID Attendance System - Kart okutmaya hazir (cikmak icin q)")
    while True:
        rfid = input("RFID UID okut: ").strip()
        if rfid.lower() == 'q':
            break
        if rfid:
            mark_attendance(rfid)
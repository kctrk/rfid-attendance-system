# RFID-Based Attendance System

A lightweight, offline attendance system using Python and SQLite. Designed for classrooms and labs with RFID cards. It records entry/exit times and generates daily attendance reports.

### Project Files
- `.gitignore` - Ignores database and cache files
- `database.py` - Creates SQLite tables (students, attendance)
- `student_manager.py` - Add new students with RFID UID
- `rfid_attendance.py` - Main attendance logic (entry/exit with card scan)
- `report.py` - Generates daily present/absent report
- `requirements.txt` - Project dependencies
- `attendance.db` - Local database (ignored on GitHub)

### Features
- Add student with unique RFID UID
- Scan card to mark Entry and Exit
- Prevents duplicate entry on same day
- Daily report: Present / Absent students
- Offline and fast (SQLite)

### Installation
```bash
git clone https://github.com/BusraKocaturk/rfid-attendance-system.git
cd rfid-attendance-system
pip install -r requirements.txt

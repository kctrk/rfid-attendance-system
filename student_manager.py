import sqlite3
import argparse
import sys
from database import init_db
DB_NAME="attendance.db"
def add_student(name,rfid_uid,department):
    conn=sqlite3.connect(DB_NAME)
    c=conn.cursor()
    try:
        c.execute(
            "INSERT INTO students(name,rfid_uid,department) VALUES (?,?,?)",
            (name,rfid_uid,department)
        )
        conn.commit()
        print(f"succes,student added:{name}| UID:{rfid_uid}")
        return True
    except sqlite3.IntegrityError:
        print(f"error,RFID UID already exists {rfid_uid}")
        return False
    finally:
        conn.close()
def get_student_by_rfid(rfid_uid):
    conn=sqlite3.connect(DB_NAME)
    c=conn.cursor()
    c.execute("SELECT id,name FROM students WHERE rfid_uid=?",(rfid_uid,))
    student=c.fetchone()
    conn.close()
   
def list_students():
    conn=sqlite3.connect(DB_NAME)
    c=conn.cursor()
    c.execute("SELECT id,name,rfid_uid,department FROM students")
    students=c.fetchall()
    conn.close()
    print(f"student list")
    for i in students:
         print(f"ID: {[0]} | Name: {[1]} | RFID: {[2]} | Dept: {[3]}")
         return students
if __name__=="__main__":
 init_db()
 parser=argparse.ArgumentParser(description="Student Management CLI")
 parser.add_argument("--name",type=str,help="Student full name")
 parser.add_argument("--rfid",type=str,help="RFID UID")
 parser.add_argument("--dept", type=str,help="Department")
 parser.add_argument("--list",action="store_true",help="list all students")
args=parser.parse_args()

if args.list:
    list_students()
elif args.name and args.rfid and args.dept:
    add_student(args.name,args.rfid,args.dept)
    list_students()
else:
    print(f"Interactive mode _enter student info:")
    name=input("name:")
    rfid=input("RFID UID:")
    dept=input("Department:")
    if name and rfid and dept:
        add_student(name,rfid,dept)
        list_students()
    else:
        print(f"All fields required")
        sys.exit(1)


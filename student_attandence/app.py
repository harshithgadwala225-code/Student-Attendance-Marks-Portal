import streamlit as st
import mysql.connector
from datetime import date

# Database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="H7jai,5ram",
        database="studentatt_db"
    )
conn = get_connection()
cursor = conn.cursor()

#App title + Navigation
st.title("🎓 Student Attendance & Marks Portal")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "Mark Attendance", "Add Marks", "View Reports"]
)

if menu == "Add Student":
    st.header("➕ Add Student")

    with st.form("student_form"):
        roll_no = st.text_input("Roll No")
        name = st.text_input("Student Name")
        student_class = st.selectbox("Class", ["DS(A)", "DS(B)", "DS(C)", "DS(D)","DS(E)"])
        submit = st.form_submit_button("Add Student")

        if submit:
            try:
                cursor.execute(
                 "INSERT INTO studentsatt (roll_no, name, class) VALUES (%s, %s, %s)",
                (roll_no, name, student_class)
                )
                conn.commit()

                st.success("Student added successfully!")
            except:
                st.error("Roll No already exists!")
if menu == "Mark Attendance":
    st.header("📅 Mark Attendance")
    studentsatt = cursor.execute("SELECT id, name FROM studentsatt").fetchall()

    if studentsatt:
        student_dict = {name: sid for sid, name in studentsatt}

        student_name = st.selectbox("Select Student", student_dict.keys())
        attendance_date = st.date_input("Date", date.today())
        status = st.radio("Status", ["Present", "Absent"])

        if st.button("Submit Attendance"):
            cursor.execute(
                "INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)",
                (student_dict[student_name], str(attendance_date), status)
            )
            conn.commit()
            st.success("Attendance marked!")
    else:
        st.error("No students found!")
if menu == "Add Marks":
    st.header("📝 Add Marks")

    studentsatt = cursor.execute("SELECT id, name FROM studentsatt").fetchall()

    if studentsatt:
        student_dict = {name: sid for sid, name in studentsatt}

        student_name = st.selectbox("Student", student_dict.keys())
        subject = st.selectbox("Subject", ["Maths", "Science", "English"])
        marks = st.number_input("Marks", 0, 100)

        if st.button("Add Marks"):
            cursor.execute(
                "INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)",
                (student_dict[student_name], subject, marks)
            )
            conn.commit()
            st.success("Marks added!")
if menu == "View Reports":
    st.header("📊 Reports")

    studentsatt = cursor.execute("SELECT id, name FROM studentsatt").fetchall()

    if studentsatt:
        student_dict = {name: sid for sid, name in studentsatt}
        student_name = st.selectbox("Select Studentatt", student_dict.keys())

        # Attendance history
        attendance_data = cursor.execute(
            "SELECT date, status FROM attendance WHERE student_id=?",
            (student_dict[student_name],)
        ).fetchall()

        st.subheader("Attendance History")
        st.dataframe(attendance_data)
        # STEP 10: Attendance Percentage Calculation
        total_days = len(attendance_data)
        present_days = len([a for a in attendance_data if a[1] == "Present"])

        if total_days > 0:
            attendance_percentage = (present_days / total_days) * 100
            st.info(f"Attendance Percentage: {attendance_percentage:.2f}%")
        marks_data = cursor.execute(
            "SELECT subject, marks FROM marks WHERE student_id=?",
            (student_dict[student_name],)
        ).fetchall()

        st.subheader("Marks & Result")

        if marks_data:
            for subject, mark in marks_data:
                if mark >= 40:
                    st.success(f"{subject}: {mark} - PASS")
                else:
                    st.error(f"{subject}: {mark} - FAIL")

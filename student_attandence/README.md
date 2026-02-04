🎓 Student Attendance & Marks Portal

A simple web application built using Streamlit and MySQL to manage student details, attendance, and subject-wise marks.
This project helps in storing records digitally and viewing attendance percentage and pass/fail status easily.

📌 Features

Add student details (Roll No, Name, Class)

Mark daily attendance (Present / Absent)

Add subject-wise marks for students

View attendance history

Calculate total attendance percentage

Display pass/fail status based on marks

Data stored securely in a MySQL database

🛠️ Technologies Used

Python

Streamlit – for building the web interface

MySQL – for database management

mysql-connector-python – to connect Streamlit with MySQL

🗂️ Database Structure
students

id (Primary Key)

roll_no (Unique)

name

class

attendance

id (Primary Key)

student_id (Foreign Key)

date

status

marks

id (Primary Key)

student_id (Foreign Key)

subject

marks

🚀 How to Run the Project

Clone this repository

git clone <your-repo-link>


Install required packages

pip install -r requirements.txt


Create the database and tables in MySQL Workbench using database.sql

Update MySQL credentials in app.py

host="localhost"
user="root"
password="your_password"
database="studentatt_db"


Run the Streamlit app

streamlit run app.py

📸 Screenshots

Screenshots of the application UI are available in the screenshots/ folder.

🧠 Learning Outcomes

Learned how to connect Streamlit with MySQL

Understood CRUD operations with a real database

Gained hands-on experience with database relationships

Improved understanding of backend–frontend integration

📌 Future Improvements

Add login authentication

Export attendance and marks as Excel/PDF

Add charts for attendance visualization

Improve UI styling

👤 Author

Harshith Gadwala
(Student Project – Learning Purpose)
# 🎓 Smart Campus Utility System

A modern **Flask-based Smart Campus Utility System** that streamlines communication and academic management between students and teachers.

Designed as a college mini project, this application provides attendance tracking, task management, study notes, notices, timetable management, and student information in one platform.

---

## 📸 Project Preview

### 🏠 Home Page

![Home](screenshots/home.jpeg)

---

### 👨‍🏫 Teacher Dashboard

![Teacher Dashboard](screenshots/teacher_dashboard.jpeg)

---

### 👨‍🎓 Student Dashboard

![Student Dashboard](screenshots/student_dashboard.jpeg)

---

### 📅 Attendance Management

![Attendance](screenshots/attendance.jpeg)

---

### 👥 Student Management

![Student Management](screenshots/student_management.jpeg)

---

### 📢 Notice Management

![Notice](screenshots/notice.jpeg)


## 🌟 Project Highlights

- 🎓 Dual Portal (Student & Teacher)
- 📅 Attendance Tracking with Monthly Reports
- 📝 Task Assignment & Completion
- 📚 Notes Sharing
- 📢 Notice Board
- 🗓 Timetable Management
- 🏫 Department & Roll Number Management
- 🌙 Dark Mode Support
- 📱 Responsive UI
- 🔐 Authentication using Flask Sessions

# ✨ Features

## 👨‍🏫 Teacher Module

- Secure Teacher Login
- Mark Student Attendance
- View Previous Attendance Records
- Monthly Attendance Tracking
- Assign Tasks to:
  - Individual Student
  - All Students
- Upload Notes to:
  - Individual Student
  - All Students
- Publish Notices
- Manage Timetable
- View All Assigned Tasks
- Student Management
- Department-wise Student Filter

---

## 👨‍🎓 Student Module

- Student Registration
- Secure Login
- View Attendance
- Monthly Attendance Filter
- Attendance Percentage
- View Assigned Tasks
- Mark Tasks as Completed
- View Study Notes
- View Notices
- View Timetable
- View Personal Profile
- Department & Roll Number Information

---

# 🎨 UI Features

- Modern Responsive Interface
- Dark Mode
- Flash Success/Error Messages
- Font Awesome Icons
- Dashboard Cards
- Responsive Tables
- Search & Filter
- Mobile Friendly Design

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Flask | Web Framework |
| SQLAlchemy | ORM |
| SQLite | Database |
| HTML5 | Frontend |
| CSS3 | Styling |
| Jinja2 | Templates |
| Font Awesome | Icons |

---

# 📂 Project Structure

```
smart_campus/
│
├── app.py
├── smart_campus.db
│
├── database/
│   └── db.py
│
├── models/
│   ├── user.py
│   ├── attendance.py
│   ├── task.py
│   ├── notice.py
│   ├── timetable.py
│   └── note.py
│
├── templates/
│
├── static/
│   └── css/
│       └── style.css
│
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/smart-campus-utility-system.git
```

Move into the project

```bash
cd smart-campus-utility-system
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```


# 👨‍🏫 Demo Teacher Login

Email

```
teacher@test.com
```

Password

```
teacher123
```

---

# 📌 Future Improvements

- Email Notifications
- File Uploads for Notes
- Student Profile Photos
- Password Encryption
- Admin Panel
- Charts & Analytics Dashboard
- Attendance Export to Excel/PDF
- QR Code Attendance
- Online Assignment Submission

---

# 👨‍💻 Developer

**Harshit Gautam**

College Mini Project

---

# 📄 License

This project is developed for educational purposes.
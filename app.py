from models.note import Note
from flask import Flask, render_template, request, session, redirect,flash
from database.db import db
from models.user import User
from models.task import Task
from models.attendance import Attendance
from models.notice import Notice
from models.timetable import Timetable
from datetime import date
from datetime import datetime
import os

os.makedirs("instance", exist_ok=True)
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "smart_campus_secret")

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///smart_campus.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/")                                                        #home
def home():
    return render_template("home.html")

@app.route("/student/login", methods=["GET", "POST"])
def student_login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email,
            password=password,
            role="student"
        ).first()

        if user:

            session["user_id"] = user.id
            session["user_name"] = user.name
            session["role"] = user.role

            flash(f"Welcome, {user.name}!")

            return redirect("/student-dashboard")

        flash("❌ Invalid Email or Password!")

    return render_template("student_login.html")

@app.route("/teacher/login", methods=["GET", "POST"])
def teacher_login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        teacher = User.query.filter_by(
            email=email,
            password=password,
            role="teacher"
        ).first()

        if teacher:

            session["user_id"] = teacher.id
            session["user_name"] = teacher.name
            session["role"] = teacher.role

            flash(f"Welcome, {teacher.name}!")

            return redirect("/teacher-dashboard")

        flash("❌ Invalid Teacher Credentials!")

    return render_template("teacher_login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        roll_no = request.form["roll_no"]
        department = request.form["department"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered!")
            return redirect("/signup")

        existing_roll = User.query.filter_by(
            roll_no=roll_no
        ).first()

        if existing_roll:
            flash("Roll Number already exists!")
            return redirect("/signup")

        new_user = User(
            name=name,
            email=email,
            password=password,
            role="student",
            roll_no=roll_no,
            department=department
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration Successful!")

        return redirect("/student/login")

    return render_template("signup.html")

@app.route("/tasks")
def tasks():

    my_tasks = Task.query.filter_by(
        student_id=session["user_id"]
    ).all()

    return render_template(
        "tasks.html",
        tasks=my_tasks
    )

@app.route("/notes")
def notes():

    my_notes = Note.query.filter_by(
        student_id=session["user_id"]
    ).all()

    return render_template(
        "notes.html",
        notes=my_notes
    )

@app.route("/attendance")
def attendance():

    if "user_id" not in session:
        return redirect("/student/login")

    selected_month = request.args.get("month")

    query = Attendance.query.filter_by(
        student_id=session["user_id"]
    )

    if selected_month:
        query = query.filter(Attendance.date.like(f"{selected_month}%"))

    records = query.order_by(Attendance.date.desc()).all()

    present = sum(1 for record in records if record.status == "Present")
    absent = sum(1 for record in records if record.status == "Absent")

    total = present + absent

    percentage = 0

    if total > 0:
        percentage = round((present / total) * 100, 2)

    return render_template(
        "attendance.html",
        records=records,
        present=present,
        absent=absent,
        total=total,
        percentage=percentage,
        selected_month=selected_month
    )

@app.route("/notices")                                    #notices
def notices():

    all_notices=Notice.query.order_by(
        Notice.id.desc()
    ).all()

    return render_template(

        "notices.html",

        notices=all_notices
    )     


@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect("/student/login")

    student = User.query.get(session["user_id"])

    return render_template(
        "profile.html",
        student=student
    )

@app.route("/students")
def students():

    if "role" not in session or session["role"] != "teacher":
        return redirect("/teacher/login")

    # Get selected department from URL
    selected_department = request.args.get("department")

    # Get all departments for dropdown
    departments = db.session.query(User.department)\
        .filter_by(role="student")\
        .distinct()\
        .order_by(User.department)\
        .all()

    department_list = [d[0] for d in departments if d[0]]

    # Filter students
    if selected_department:
        students = User.query.filter_by(
            role="student",
            department=selected_department
        ).order_by(User.roll_no).all()
    else:
        students = User.query.filter_by(
            role="student"
        ).order_by(User.roll_no).all()

    student_list = []

    for student in students:

        task_count = Task.query.filter_by(
            student_id=student.id
        ).count()

        student_list.append({
            "student": student,
            "task_count": task_count
        })

    return render_template(
        "students.html",
        students=student_list,
        departments=department_list,
        selected_department=selected_department
    )
@app.route("/manage-attendance", methods=["GET", "POST"])
def manage_attendance():

    if "role" not in session or session["role"] != "teacher":
        return redirect("/teacher/login")

    students = User.query.filter_by(role="student").all()

    if request.method == "POST":

        selected_date = request.form["attendance_date"]

        for student in students:

            status = request.form.get(f"student_{student.id}")

            attendance = Attendance.query.filter_by(
                student_id=student.id,
                date=selected_date
            ).first()

            if attendance:
                attendance.status = status

            else:
                attendance = Attendance(
                    student_id=student.id,
                    date=selected_date,
                    status=status
                )

                db.session.add(attendance)

        db.session.commit()

        flash("✅ Attendance saved successfully!")

        return redirect("/manage-attendance")

    return render_template(
        "manage_attendance.html",
        students=students
    )

@app.route("/manage-notices", methods=["GET", "POST"])
def manage_notices():

    if request.method == "POST":

        title = request.form["title"]
        content = request.form["content"]

        notice = Notice(
            title=title,
            content=content,
            created_by=session["user_name"],
            created_at=datetime.now().strftime("%d-%m-%Y %H:%M")
        )

        db.session.add(notice)
        db.session.commit()

        flash("✅ Notice published successfully!")

        return redirect("/manage-notices")

    return render_template("manage_notices.html")

@app.route("/manage-timetable", methods=["GET", "POST"])
def manage_timetable():

    if request.method == "POST":

        entry = Timetable(
            day=request.form["day"],
            subject=request.form["subject"],
            time_slot=request.form["time_slot"]
        )

        db.session.add(entry)
        db.session.commit()

        flash("✅ Timetable updated successfully!")

        return redirect("/manage-timetable")

    timetable = Timetable.query.all()

    return render_template(
        "manage_timetable.html",
        timetable=timetable
    )
@app.route("/logout")                                      #log out
def logout():

    session.clear()

    return render_template("home.html")

@app.route("/manage-tasks", methods=["GET", "POST"])
def manage_tasks():

    students = User.query.filter_by(role="student").all()

    if request.method == "POST":

        title = request.form["title"]
        description = request.form["description"]
        assign_type = request.form["assign_type"]

        if assign_type == "all":

            for student in students:

                task = Task(
                    title=title,
                    description=description,
                    student_id=student.id,
                    status="Pending"
                )

                db.session.add(task)

        else:

            student_id = request.form["student_id"]

            task = Task(
                title=title,
                description=description,
                student_id=student_id,
                status="Pending"
            )

            db.session.add(task)

        db.session.commit()

        flash("✅ Task assigned successfully!")

        return redirect("/manage-tasks")

    return render_template(
        "manage_tasks.html",
        students=students
    )
@app.route("/complete-task/<int:task_id>")
def complete_task(task_id):

    task = Task.query.get(task_id)

    if task:

        task.status = "Completed"

        db.session.commit()

    return redirect("/tasks")
@app.route("/view-tasks")
def view_tasks():

    all_tasks = Task.query.all()

    task_list = []

    for task in all_tasks:

        student = User.query.get(task.student_id)

        task_list.append({
            "task": task,
            "student": student
        })

    return render_template(
        "view_tasks.html",
        tasks=task_list
    )

@app.route("/timetable")
def timetable():

    timetable = Timetable.query.all()

    return render_template(
        "timetable.html",
        timetable=timetable
    )

@app.route("/manage-notes", methods=["GET", "POST"])
def manage_notes():

    students = User.query.filter_by(role="student").all()

    if request.method == "POST":

        title = request.form["title"]
        content = request.form["content"]
        assign_type = request.form["assign_type"]

        if assign_type == "all":

            for student in students:

                note = Note(
                    title=title,
                    content=content,
                    student_id=student.id
                )

                db.session.add(note)

        else:

            note = Note(
                title=title,
                content=content,
                student_id=request.form["student_id"]
            )

            db.session.add(note)

        db.session.commit()

        flash("✅ Notes published successfully!")

        return redirect("/manage-notes")

    return render_template(
        "manage_notes.html",
        students=students
    )


@app.route("/student-dashboard")
def student_dashboard():

    if "user_id" not in session or session["role"] != "student":
        return redirect("/student/login")

    return render_template(
        "student_dashboard.html",
        name=session["user_name"]
    )

@app.route("/teacher-dashboard")
def teacher_dashboard():

    if "user_id" not in session or session["role"] != "teacher":
        return redirect("/teacher/login")

    total_students = User.query.filter_by(role="student").count()

    total_tasks = Task.query.count()

    total_notices = Notice.query.count()

    total_notes = Note.query.count()

    today = str(date.today())

    present_today = Attendance.query.filter_by(
        date=today,
        status="Present"
    ).count()

    return render_template(
        "teacher_dashboard.html",
        name=session["user_name"],
        total_students=total_students,
        total_tasks=total_tasks,
        total_notices=total_notices,
        total_notes=total_notes,
        present_today=present_today
    )


if __name__ == "__main__":
    with app.app_context():

        db.create_all()

        teacher = User.query.filter_by(
            email="teacher@test.com"
        ).first()

        if not teacher:

            teacher = User(
                name="Teacher",
                email="teacher@test.com",
                password="teacher123",
                role="teacher"
            )

            db.session.add(teacher)
            db.session.commit()

    app.run(debug=True)
from flask import (
    Blueprint,
    render_template,
    request,
    redirect
)

from models import (
    db,
    Student,
    Course,
    Enrollment
)

from services.student_service import (
    create_student,
    update_student,
    delete_student
)


student_bp = Blueprint(
    "student_bp",
    __name__
)


# HOME PAGE
@student_bp.route("/")
def home():

    students = Student.query.all()

    return render_template(
        "index.html",
        students=students
    )


# CREATE STUDENT PAGE
@student_bp.route("/student/create")
def create_student_page():

    courses = Course.query.all()

    return render_template(
        "create_student.html",
        courses=courses
    )


# CREATE STUDENT POST
@student_bp.route(
    "/student/create",
    methods=["POST"]
)
def create_student_post():

    roll = request.form.get("roll")

    first_name = request.form.get("f_name")

    last_name = request.form.get("l_name")

    selected_courses = request.form.getlist("courses")

    student = create_student(
        roll,
        first_name,
        last_name,
        selected_courses
    )

    if student is None:

        return "Roll Number Already Exists"

    return redirect("/")


# STUDENT DETAILS
@student_bp.route("/student/<int:student_id>")
def student_details(student_id):

    student = Student.query.get(student_id)

    courses = [
        enrollment.course
        for enrollment in student.enrollments
    ]

    return render_template(
        "student_details.html",
        student=student,
        courses=courses
    )


# UPDATE PAGE
@student_bp.route(
    "/student/<int:student_id>/update"
)
def update_student_page(student_id):

    student = Student.query.get(student_id)

    courses = Course.query.all()

    enrolled_course_ids = [
        enrollment.ecourse_id
        for enrollment in student.enrollments
    ]

    return render_template(
        "update_student.html",
        student=student,
        courses=courses,
        enrolled_course_ids=enrolled_course_ids
    )


# UPDATE POST
@student_bp.route(
    "/student/<int:student_id>/update",
    methods=["POST"]
)
def update_student_post(student_id):

    student = Student.query.get(student_id)

    first_name = request.form.get("f_name")

    last_name = request.form.get("l_name")

    selected_courses = request.form.getlist("courses")

    update_student(
        student,
        first_name,
        last_name,
        selected_courses
    )

    return redirect("/")


# DELETE STUDENT
@student_bp.route(
    "/student/<int:student_id>/delete"
)
def delete_student_route(student_id):

    student = Student.query.get(student_id)

    delete_student(student)

    return redirect("/")
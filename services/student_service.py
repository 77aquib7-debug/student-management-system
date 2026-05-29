from models import (
    db,
    Student,
    Enrollment
)


def create_student(
    roll,
    first_name,
    last_name,
    selected_courses
):

    existing_student = Student.query.filter_by(
        roll_number=roll
    ).first()

    if existing_student:

        return None

    student = Student(
        roll_number=roll,
        first_name=first_name,
        last_name=last_name
    )

    db.session.add(student)

    db.session.commit()

    for course_id in selected_courses:

        enrollment = Enrollment(
            estudent_id=student.student_id,
            ecourse_id=course_id
        )

        db.session.add(enrollment)

    db.session.commit()

    return student


def update_student(
    student,
    first_name,
    last_name,
    selected_courses
):

    student.first_name = first_name

    student.last_name = last_name

    Enrollment.query.filter_by(
        estudent_id=student.student_id
    ).delete()

    for course_id in selected_courses:

        enrollment = Enrollment(
            estudent_id=student.student_id,
            ecourse_id=course_id
        )

        db.session.add(enrollment)

    db.session.commit()


def delete_student(student):

    db.session.delete(student)

    db.session.commit()
from . import db


class Student(db.Model):

    __tablename__ = "student"

    student_id = db.Column(
        db.Integer,
        primary_key=True
    )

    roll_number = db.Column(
        db.String,
        unique=True,
        nullable=False
    )

    first_name = db.Column(
        db.String,
        nullable=False
    )

    last_name = db.Column(db.String)

    enrollments = db.relationship(
        "Enrollment",
        backref="student",
        cascade="all, delete"
    )

    def __repr__(self):

        return (
            f"Student("
            f"id={self.student_id}, "
            f"roll={self.roll_number})"
        )
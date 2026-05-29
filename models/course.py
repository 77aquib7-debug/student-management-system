from . import db


class Course(db.Model):

    __tablename__ = "course"

    course_id = db.Column(
        db.Integer,
        primary_key=True
    )

    course_code = db.Column(
        db.String,
        unique=True,
        nullable=False
    )

    course_name = db.Column(
        db.String,
        nullable=False
    )

    course_description = db.Column(db.String)

    enrollments = db.relationship(
        "Enrollment",
        backref="course"
    )

    def __repr__(self):

        return (
            f"Course("
            f"id={self.course_id}, "
            f"name={self.course_name})"
        )
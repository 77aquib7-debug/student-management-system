from . import db


class Enrollment(db.Model):

    __tablename__ = "enrollments"

    enrollment_id = db.Column(
        db.Integer,
        primary_key=True
    )

    estudent_id = db.Column(
        db.Integer,
        db.ForeignKey("student.student_id"),
        nullable=False
    )

    ecourse_id = db.Column(
        db.Integer,
        db.ForeignKey("course.course_id"),
        nullable=False
    )

    def __repr__(self):

        return (
            f"Enrollment("
            f"student={self.estudent_id}, "
            f"course={self.ecourse_id})"
        )
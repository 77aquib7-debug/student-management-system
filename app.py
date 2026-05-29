from flask import Flask

from config import Config

from models import (
    db,
    Course
)

from routes.student_routes import student_bp


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(student_bp)

    with app.app_context():

        db.create_all()

        # SEED COURSES
        if Course.query.count() == 0:

            courses = [

                Course(
                    course_code="CSE01",
                    course_name="MAD I",
                    course_description="Modern Application Development I"
                ),

                Course(
                    course_code="CSE02",
                    course_name="DBMS",
                    course_description="Database Management Systems"
                ),

                Course(
                    course_code="CSE03",
                    course_name="PDSA",
                    course_description="Programming Data Structures Algorithms"
                ),

                Course(
                    course_code="BST13",
                    course_name="BDM",
                    course_description="Business Data Management"
                )
            ]

            db.session.add_all(courses)

            db.session.commit()

            print("Courses Seeded Successfully")

    return app


app = create_app()


if __name__ == "__main__":

    app.run(debug=True)
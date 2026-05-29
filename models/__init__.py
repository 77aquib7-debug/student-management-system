from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .student import Student
from .course import Course
from .enrollment import Enrollment
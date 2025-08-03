from flask_sqlalchemy import SQLAlchemy

# Initialize db instance
db = SQLAlchemy()

# Import all models
from .user import User
from .student import Student, Enrollment
from .course import Course
from .attendance_log import AttendanceLog

# Make all models available when importing from models
__all__ = ['db', 'User', 'Student', 'Enrollment', 'Course', 'AttendanceLog']


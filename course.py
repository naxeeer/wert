from datetime import datetime
from . import db

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    exam_date = db.Column(db.Date, nullable=True)
    exam_time = db.Column(db.Time, nullable=True)
    venue = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    enrollments = db.relationship('Enrollment', back_populates='course', cascade='all, delete-orphan')
    attendance_logs = db.relationship('AttendanceLog', back_populates='course', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Course {self.course_id}: {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'course_id': self.course_id,
            'name': self.name,
            'department': self.department,
            'exam_date': self.exam_date.isoformat() if self.exam_date else None,
            'exam_time': self.exam_time.isoformat() if self.exam_time else None,
            'venue': self.venue,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'enrolled_students_count': len(self.enrollments)
        }


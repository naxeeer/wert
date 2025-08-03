from datetime import datetime
from . import db

class AttendanceLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    verification_method = db.Column(db.String(50), nullable=False)  # 'face_and_fingerprint', 'face_only', etc.
    status = db.Column(db.String(20), default='present', nullable=False)  # 'present', 'late', etc.
    notes = db.Column(db.Text, nullable=True)
    
    # Relationships
    student = db.relationship('Student', back_populates='attendance_logs')
    course = db.relationship('Course', back_populates='attendance_logs')

    def __repr__(self):
        return f'<AttendanceLog Student:{self.student_id} Course:{self.course_id} {self.timestamp}>'

    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'course_id': self.course_id,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'verification_method': self.verification_method,
            'status': self.status,
            'notes': self.notes,
            'student_name': self.student.name if self.student else None,
            'course_name': self.course.name if self.course else None
        }


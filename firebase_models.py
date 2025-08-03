from datetime import datetime
from src.firebase_config import get_firestore_client
from google.cloud.firestore_v1.base_query import FieldFilter
import uuid

class FirebaseModel:
    """Base class for Firebase Firestore models"""
    
    def __init__(self, collection_name):
        self.db = get_firestore_client()
        self.collection_name = collection_name
        self.collection = self.db.collection(collection_name)
    
    def create(self, data):
        """Create a new document"""
        data['created_at'] = datetime.utcnow()
        data['updated_at'] = datetime.utcnow()
        doc_ref = self.collection.add(data)
        return doc_ref[1].id, data
    
    def get_by_id(self, doc_id):
        """Get document by ID"""
        doc = self.collection.document(doc_id).get()
        if doc.exists:
            data = doc.to_dict()
            data['id'] = doc.id
            return data
        return None
    
    def get_all(self):
        """Get all documents in collection"""
        docs = self.collection.stream()
        results = []
        for doc in docs:
            data = doc.to_dict()
            data['id'] = doc.id
            results.append(data)
        return results
    
    def update(self, doc_id, data):
        """Update document by ID"""
        data['updated_at'] = datetime.utcnow()
        self.collection.document(doc_id).update(data)
        return self.get_by_id(doc_id)
    
    def delete(self, doc_id):
        """Delete document by ID"""
        self.collection.document(doc_id).delete()
        return True
    
    def query(self, field, operator, value):
        """Query documents by field"""
        docs = self.collection.where(filter=FieldFilter(field, operator, value)).stream()
        results = []
        for doc in docs:
            data = doc.to_dict()
            data['id'] = doc.id
            results.append(data)
        return results

class StudentModel(FirebaseModel):
    """Student model for Firestore"""
    
    def __init__(self):
        super().__init__('students')
    
    def create_student(self, student_data):
        """Create a new student"""
        # Check if student_id already exists
        existing = self.query('student_id', '==', student_data['student_id'])
        if existing:
            raise ValueError('Student ID already exists')
        
        required_fields = ['student_id', 'name', 'class_name', 'department', 'faculty']
        for field in required_fields:
            if field not in student_data:
                raise ValueError(f'Missing required field: {field}')
        
        return self.create(student_data)
    
    def get_by_student_id(self, student_id):
        """Get student by student_id"""
        results = self.query('student_id', '==', student_id)
        return results[0] if results else None
    
    def enroll_in_course(self, student_id, course_id):
        """Enroll student in a course"""
        student = self.get_by_student_id(student_id)
        if not student:
            raise ValueError('Student not found')
        
        enrolled_courses = student.get('enrolled_courses', [])
        if course_id not in enrolled_courses:
            enrolled_courses.append(course_id)
            self.update(student['id'], {'enrolled_courses': enrolled_courses})
        
        return True
    
    def unenroll_from_course(self, student_id, course_id):
        """Unenroll student from a course"""
        student = self.get_by_student_id(student_id)
        if not student:
            raise ValueError('Student not found')
        
        enrolled_courses = student.get('enrolled_courses', [])
        if course_id in enrolled_courses:
            enrolled_courses.remove(course_id)
            self.update(student['id'], {'enrolled_courses': enrolled_courses})
        
        return True

class CourseModel(FirebaseModel):
    """Course model for Firestore"""
    
    def __init__(self):
        super().__init__('courses')
    
    def create_course(self, course_data):
        """Create a new course"""
        # Check if course_id already exists
        existing = self.query('course_id', '==', course_data['course_id'])
        if existing:
            raise ValueError('Course ID already exists')
        
        required_fields = ['course_id', 'name', 'department']
        for field in required_fields:
            if field not in course_data:
                raise ValueError(f'Missing required field: {field}')
        
        return self.create(course_data)
    
    def get_by_course_id(self, course_id):
        """Get course by course_id"""
        results = self.query('course_id', '==', course_id)
        return results[0] if results else None
    
    def get_today_courses(self):
        """Get courses scheduled for today"""
        today = datetime.utcnow().date().isoformat()
        return self.query('exam_date', '==', today)
    
    def get_enrolled_students(self, course_id):
        """Get students enrolled in this course"""
        student_model = StudentModel()
        all_students = student_model.get_all()
        enrolled_students = []
        
        for student in all_students:
            enrolled_courses = student.get('enrolled_courses', [])
            if course_id in enrolled_courses:
                enrolled_students.append(student)
        
        return enrolled_students

class AttendanceLogModel(FirebaseModel):
    """Attendance log model for Firestore"""
    
    def __init__(self):
        super().__init__('attendance_logs')
    
    def log_attendance(self, student_id, course_id, verification_method='face_and_fingerprint', status='present', notes=None):
        """Log student attendance"""
        attendance_data = {
            'student_id': student_id,
            'course_id': course_id,
            'timestamp': datetime.utcnow(),
            'verification_method': verification_method,
            'status': status,
            'notes': notes
        }
        
        return self.create(attendance_data)
    
    def get_course_attendance(self, course_id):
        """Get attendance for a specific course"""
        return self.query('course_id', '==', course_id)
    
    def get_student_attendance(self, student_id):
        """Get attendance for a specific student"""
        return self.query('student_id', '==', student_id)
    
    def get_attendance_by_date(self, date_str):
        """Get attendance for a specific date"""
        # This is a simplified version - in practice, you might want to query by date range
        logs = self.get_all()
        filtered_logs = []
        
        for log in logs:
            if log.get('timestamp'):
                log_date = log['timestamp'].date().isoformat()
                if log_date == date_str:
                    filtered_logs.append(log)
        
        return filtered_logs

# Initialize model instances
student_model = StudentModel()
course_model = CourseModel()
attendance_model = AttendanceLogModel()


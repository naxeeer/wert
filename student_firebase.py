from flask import Blueprint, jsonify, request
from src.models.firebase_models import student_model, course_model

student_bp = Blueprint('student_firebase', __name__)

@student_bp.route('/students', methods=['GET'])
def get_students():
    """Get all students"""
    try:
        students = student_model.get_all()
        return jsonify(students), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students', methods=['POST'])
def create_student():
    """Create a new student"""
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['student_id', 'name', 'class_name', 'department', 'faculty']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        doc_id, student_data = student_model.create_student(data)
        student_data['id'] = doc_id
        
        return jsonify(student_data), 201
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students/<string:doc_id>', methods=['GET'])
def get_student(doc_id):
    """Get student by document ID"""
    try:
        student = student_model.get_by_id(doc_id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        return jsonify(student), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students/<string:doc_id>', methods=['PUT'])
def update_student(doc_id):
    """Update student by document ID"""
    try:
        data = request.json
        student = student_model.update(doc_id, data)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        return jsonify(student), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students/<string:doc_id>', methods=['DELETE'])
def delete_student(doc_id):
    """Delete student by document ID"""
    try:
        student_model.delete(doc_id)
        return '', 204
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students/by-student-id/<string:student_id>', methods=['GET'])
def get_student_by_student_id(student_id):
    """Get student by student_id"""
    try:
        student = student_model.get_by_student_id(student_id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        return jsonify(student), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students/enroll', methods=['POST'])
def enroll_student_in_course():
    """Enroll student in a course"""
    try:
        data = request.json
        student_id = data.get('student_id')
        course_id = data.get('course_id')
        
        if not student_id or not course_id:
            return jsonify({'error': 'student_id and course_id are required'}), 400
        
        # Check if course exists
        course = course_model.get_by_course_id(course_id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        
        student_model.enroll_in_course(student_id, course_id)
        return jsonify({'message': 'Student enrolled successfully'}), 200
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/students/unenroll', methods=['POST'])
def unenroll_student_from_course():
    """Unenroll student from a course"""
    try:
        data = request.json
        student_id = data.get('student_id')
        course_id = data.get('course_id')
        
        if not student_id or not course_id:
            return jsonify({'error': 'student_id and course_id are required'}), 400
        
        student_model.unenroll_from_course(student_id, course_id)
        return jsonify({'message': 'Student unenrolled successfully'}), 200
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Arduino/Hardware specific endpoints
@student_bp.route('/verify-face', methods=['POST'])
def verify_face():
    """Verify student face (for Arduino integration)"""
    try:
        data = request.json
        # In a real implementation, this would process the face image
        # For now, we'll use student_id as a placeholder
        student_id = data.get('student_id')
        
        if not student_id:
            return jsonify({'error': 'student_id required'}), 400
        
        student = student_model.get_by_student_id(student_id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        
        return jsonify({
            'student': student,
            'verified': True
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@student_bp.route('/verify-fingerprint', methods=['POST'])
def verify_fingerprint():
    """Verify student fingerprint (for Arduino integration)"""
    try:
        data = request.json
        student_id = data.get('student_id')
        fingerprint_template_id = data.get('fingerprint_template_id')
        
        if not student_id or fingerprint_template_id is None:
            return jsonify({'error': 'student_id and fingerprint_template_id required'}), 400
        
        student = student_model.get_by_student_id(student_id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        
        # Check if fingerprint matches
        if student.get('fingerprint_template_id') == fingerprint_template_id:
            return jsonify({
                'student': student,
                'verified': True
            }), 200
        else:
            return jsonify({
                'verified': False,
                'error': 'Fingerprint mismatch'
            }), 400
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


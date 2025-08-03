from flask import Blueprint, jsonify, request, make_response
from src.models.firebase_models import attendance_model, student_model, course_model
from datetime import datetime
import csv
import io

attendance_bp = Blueprint('attendance_firebase', __name__)

@attendance_bp.route('/attendance', methods=['GET'])
def get_attendance():
    """Get all attendance logs"""
    try:
        logs = attendance_model.get_all()
        return jsonify(logs), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/attendance', methods=['POST'])
def log_attendance():
    """Log student attendance"""
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['student_id', 'course_id']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Verify student exists
        student = student_model.get_by_student_id(data['student_id'])
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        
        # Verify course exists
        course = course_model.get_by_course_id(data['course_id'])
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        
        # Check if student is enrolled in the course
        enrolled_courses = student.get('enrolled_courses', [])
        if data['course_id'] not in enrolled_courses:
            return jsonify({'error': 'Student not enrolled in this course'}), 400
        
        doc_id, log_data = attendance_model.log_attendance(
            student_id=data['student_id'],
            course_id=data['course_id'],
            verification_method=data.get('verification_method', 'face_and_fingerprint'),
            status=data.get('status', 'present'),
            notes=data.get('notes')
        )
        
        log_data['id'] = doc_id
        log_data['student_name'] = student['name']
        log_data['course_name'] = course['name']
        
        return jsonify(log_data), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/attendance/course/<string:course_id>', methods=['GET'])
def get_course_attendance(course_id):
    """Get attendance for a specific course"""
    try:
        logs = attendance_model.get_course_attendance(course_id)
        
        # Enrich with student and course names
        for log in logs:
            student = student_model.get_by_student_id(log['student_id'])
            course = course_model.get_by_course_id(log['course_id'])
            log['student_name'] = student['name'] if student else 'Unknown'
            log['course_name'] = course['name'] if course else 'Unknown'
        
        return jsonify(logs), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/attendance/student/<string:student_id>', methods=['GET'])
def get_student_attendance(student_id):
    """Get attendance for a specific student"""
    try:
        logs = attendance_model.get_student_attendance(student_id)
        
        # Enrich with student and course names
        for log in logs:
            student = student_model.get_by_student_id(log['student_id'])
            course = course_model.get_by_course_id(log['course_id'])
            log['student_name'] = student['name'] if student else 'Unknown'
            log['course_name'] = course['name'] if course else 'Unknown'
        
        return jsonify(logs), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/attendance/date/<string:date_str>', methods=['GET'])
def get_attendance_by_date(date_str):
    """Get attendance for a specific date (YYYY-MM-DD format)"""
    try:
        logs = attendance_model.get_attendance_by_date(date_str)
        
        # Enrich with student and course names
        for log in logs:
            student = student_model.get_by_student_id(log['student_id'])
            course = course_model.get_by_course_id(log['course_id'])
            log['student_name'] = student['name'] if student else 'Unknown'
            log['course_name'] = course['name'] if course else 'Unknown'
        
        return jsonify(logs), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/attendance/export/csv', methods=['GET'])
def export_attendance_csv():
    """Export attendance logs as CSV"""
    try:
        # Get query parameters
        course_id = request.args.get('course_id')
        date_str = request.args.get('date')
        
        # Get attendance logs based on filters
        if course_id:
            logs = attendance_model.get_course_attendance(course_id)
        elif date_str:
            logs = attendance_model.get_attendance_by_date(date_str)
        else:
            logs = attendance_model.get_all()
        
        # Enrich with student and course names
        for log in logs:
            student = student_model.get_by_student_id(log['student_id'])
            course = course_model.get_by_course_id(log['course_id'])
            log['student_name'] = student['name'] if student else 'Unknown'
            log['course_name'] = course['name'] if course else 'Unknown'
        
        # Create CSV
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow([
            'Student ID', 'Student Name', 'Course ID', 'Course Name',
            'Timestamp', 'Verification Method', 'Status', 'Notes'
        ])
        
        # Write data
        for log in logs:
            writer.writerow([
                log['student_id'],
                log.get('student_name', ''),
                log['course_id'],
                log.get('course_name', ''),
                log.get('timestamp', ''),
                log.get('verification_method', ''),
                log.get('status', ''),
                log.get('notes', '')
            ])
        
        # Create response
        response = make_response(output.getvalue())
        response.headers['Content-Type'] = 'text/csv'
        response.headers['Content-Disposition'] = 'attachment; filename=attendance.csv'
        
        return response
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Arduino/Hardware specific endpoints
@attendance_bp.route('/log-attendance', methods=['POST'])
def arduino_log_attendance():
    """Log attendance from Arduino terminal"""
    try:
        data = request.json
        
        # This endpoint is specifically for Arduino integration
        # It expects student_id and course_id, and logs successful verification
        student_id = data.get('student_id')
        course_id = data.get('course_id')
        
        if not student_id or not course_id:
            return jsonify({'error': 'student_id and course_id are required'}), 400
        
        # Verify student exists and is enrolled
        student = student_model.get_by_student_id(student_id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        
        course = course_model.get_by_course_id(course_id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        
        enrolled_courses = student.get('enrolled_courses', [])
        if course_id not in enrolled_courses:
            return jsonify({'error': 'Student not enrolled in this course'}), 400
        
        # Log attendance
        doc_id, log_data = attendance_model.log_attendance(
            student_id=student_id,
            course_id=course_id,
            verification_method='face_and_fingerprint',
            status='present',
            notes='Verified via Arduino terminal'
        )
        
        return jsonify({
            'success': True,
            'message': 'Attendance logged successfully',
            'student_name': student['name'],
            'course_name': course['name']
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


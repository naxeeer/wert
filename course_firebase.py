from flask import Blueprint, jsonify, request
from src.models.firebase_models import course_model
from datetime import datetime

course_bp = Blueprint('course_firebase', __name__)

@course_bp.route('/courses', methods=['GET'])
def get_courses():
    """Get all courses"""
    try:
        courses = course_model.get_all()
        return jsonify(courses), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses', methods=['POST'])
def create_course():
    """Create a new course"""
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['course_id', 'name', 'department']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        doc_id, course_data = course_model.create_course(data)
        course_data['id'] = doc_id
        
        return jsonify(course_data), 201
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/<string:doc_id>', methods=['GET'])
def get_course(doc_id):
    """Get course by document ID"""
    try:
        course = course_model.get_by_id(doc_id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        return jsonify(course), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/<string:doc_id>', methods=['PUT'])
def update_course(doc_id):
    """Update course by document ID"""
    try:
        data = request.json
        course = course_model.update(doc_id, data)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        return jsonify(course), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/<string:doc_id>', methods=['DELETE'])
def delete_course(doc_id):
    """Delete course by document ID"""
    try:
        course_model.delete(doc_id)
        return '', 204
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/by-course-id/<string:course_id>', methods=['GET'])
def get_course_by_course_id(course_id):
    """Get course by course_id"""
    try:
        course = course_model.get_by_course_id(course_id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        return jsonify(course), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/<string:course_id>/students', methods=['GET'])
def get_course_students(course_id):
    """Get students enrolled in a course"""
    try:
        students = course_model.get_enrolled_students(course_id)
        return jsonify(students), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/today', methods=['GET'])
def get_today_courses():
    """Get courses scheduled for today"""
    try:
        courses = course_model.get_today_courses()
        return jsonify(courses), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/courses/current', methods=['GET'])
def get_current_course():
    """Get the course that should be running now (for Arduino integration)"""
    try:
        # Get today's courses
        today_courses = course_model.get_today_courses()
        
        if not today_courses:
            return jsonify(None), 200
        
        # For now, return the first course scheduled for today
        # In a real implementation, you might want more sophisticated time matching
        current_course = today_courses[0]
        
        return jsonify(current_course), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@course_bp.route('/exam-today', methods=['GET'])
def get_exam_today():
    """Get current exam info (for Arduino integration)"""
    try:
        today_courses = course_model.get_today_courses()
        
        if not today_courses:
            return jsonify({
                'exam_active': False,
                'message': 'No exam scheduled for today'
            }), 200
        
        # Return the first exam for today
        current_exam = today_courses[0]
        
        return jsonify({
            'exam_active': True,
            'course': current_exam,
            'message': f'Exam active: {current_exam["name"]}'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# SVA (Student Verification Assistant) API Documentation

## Overview

The SVA API provides endpoints for managing students, courses, and attendance tracking for the Student Verification Assistant system. It uses Firebase Firestore as the database and supports both web dashboard and Arduino terminal integration.

## Base URL

```
http://localhost:5000/api
```

## Authentication

Currently, the API does not require authentication for development. In production, implement Firebase Authentication.

## API Endpoints

### Students

#### Get All Students
```http
GET /api/students
```

**Response:**
```json
[
  {
    "id": "document_id",
    "student_id": "STU001",
    "name": "John Doe",
    "class_name": "CS101",
    "department": "Computer Science",
    "faculty": "Engineering",
    "photo_url": "https://example.com/photo.jpg",
    "fingerprint_template_id": 1,
    "enrolled_courses": ["COURSE001", "COURSE002"],
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z"
  }
]
```

#### Create Student
```http
POST /api/students
```

**Request Body:**
```json
{
  "student_id": "STU001",
  "name": "John Doe",
  "class_name": "CS101",
  "department": "Computer Science",
  "faculty": "Engineering",
  "photo_url": "https://example.com/photo.jpg",
  "fingerprint_template_id": 1
}
```

#### Get Student by ID
```http
GET /api/students/{document_id}
```

#### Get Student by Student ID
```http
GET /api/students/by-student-id/{student_id}
```

#### Update Student
```http
PUT /api/students/{document_id}
```

#### Delete Student
```http
DELETE /api/students/{document_id}
```

#### Enroll Student in Course
```http
POST /api/students/enroll
```

**Request Body:**
```json
{
  "student_id": "STU001",
  "course_id": "COURSE001"
}
```

#### Unenroll Student from Course
```http
POST /api/students/unenroll
```

**Request Body:**
```json
{
  "student_id": "STU001",
  "course_id": "COURSE001"
}
```

### Arduino Integration - Students

#### Verify Face
```http
POST /api/verify-face
```

**Request Body:**
```json
{
  "student_id": "STU001"
}
```

**Response:**
```json
{
  "student": { /* student object */ },
  "verified": true
}
```

#### Verify Fingerprint
```http
POST /api/verify-fingerprint
```

**Request Body:**
```json
{
  "student_id": "STU001",
  "fingerprint_template_id": 1
}
```

### Courses

#### Get All Courses
```http
GET /api/courses
```

#### Create Course
```http
POST /api/courses
```

**Request Body:**
```json
{
  "course_id": "COURSE001",
  "name": "Introduction to Computer Science",
  "department": "Computer Science",
  "exam_date": "2025-01-15",
  "exam_time": "09:00",
  "venue": "Room 101"
}
```

#### Get Course by ID
```http
GET /api/courses/{document_id}
```

#### Get Course by Course ID
```http
GET /api/courses/by-course-id/{course_id}
```

#### Update Course
```http
PUT /api/courses/{document_id}
```

#### Delete Course
```http
DELETE /api/courses/{document_id}
```

#### Get Course Students
```http
GET /api/courses/{course_id}/students
```

#### Get Today's Courses
```http
GET /api/courses/today
```

#### Get Current Course (Arduino)
```http
GET /api/courses/current
```

#### Get Exam Today (Arduino)
```http
GET /api/exam-today
```

### Attendance

#### Get All Attendance Logs
```http
GET /api/attendance
```

#### Log Attendance
```http
POST /api/attendance
```

**Request Body:**
```json
{
  "student_id": "STU001",
  "course_id": "COURSE001",
  "verification_method": "face_and_fingerprint",
  "status": "present",
  "notes": "Verified successfully"
}
```

#### Get Course Attendance
```http
GET /api/attendance/course/{course_id}
```

#### Get Student Attendance
```http
GET /api/attendance/student/{student_id}
```

#### Get Attendance by Date
```http
GET /api/attendance/date/{date}
```

Date format: YYYY-MM-DD

#### Export Attendance CSV
```http
GET /api/attendance/export/csv?course_id={course_id}&date={date}
```

### Arduino Integration - Attendance

#### Log Attendance (Arduino)
```http
POST /api/log-attendance
```

**Request Body:**
```json
{
  "student_id": "STU001",
  "course_id": "COURSE001"
}
```

## Error Responses

All endpoints return appropriate HTTP status codes:

- `200 OK` - Success
- `201 Created` - Resource created successfully
- `400 Bad Request` - Invalid request data
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

**Error Response Format:**
```json
{
  "error": "Error message description"
}
```

## Arduino Integration Workflow

1. **Get Current Exam:**
   ```http
   GET /api/exam-today
   ```

2. **Verify Student Face:**
   ```http
   POST /api/verify-face
   ```

3. **Verify Student Fingerprint:**
   ```http
   POST /api/verify-fingerprint
   ```

4. **Log Attendance:**
   ```http
   POST /api/log-attendance
   ```

## Data Validation

### Student Fields
- `student_id`: Required, unique string
- `name`: Required string
- `class_name`: Required string
- `department`: Required string
- `faculty`: Required string
- `photo_url`: Optional string (URL)
- `fingerprint_template_id`: Optional integer

### Course Fields
- `course_id`: Required, unique string
- `name`: Required string
- `department`: Required string
- `exam_date`: Optional string (YYYY-MM-DD format)
- `exam_time`: Optional string (HH:MM format)
- `venue`: Optional string

### Attendance Fields
- `student_id`: Required string
- `course_id`: Required string
- `verification_method`: Optional string (default: "face_and_fingerprint")
- `status`: Optional string (default: "present")
- `notes`: Optional string

## Rate Limiting

Currently no rate limiting is implemented. Consider adding rate limiting for production use.

## CORS

CORS is enabled for all origins in development. Configure appropriately for production.

## Firebase Configuration

The API requires Firebase Firestore configuration. See `FIREBASE_SETUP.md` for setup instructions.


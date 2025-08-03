# Student Verification Assistant (SVA) Web Dashboard

A comprehensive web-based management system for the Student Verification Assistant Terminal, featuring student management, course scheduling, and attendance tracking with Firebase integration.

## 🚀 Features

### 📊 Dashboard
- Real-time statistics and system status
- Quick actions for common tasks
- Recent activity monitoring
- System health indicators

### 👥 Student Management
- Complete CRUD operations for student records
- Photo URL and fingerprint template ID management
- Course enrollment/unenrollment
- Advanced search and filtering
- Bulk operations support

### 📚 Course Management
- Course creation and scheduling
- Exam date, time, and venue management
- Student enrollment tracking
- Department-wise organization

### 📈 Attendance Tracking
- Real-time attendance monitoring
- Multiple verification methods support
- Advanced filtering (by course, date, status)
- CSV export functionality
- Comprehensive attendance reports

### 🔧 Arduino Integration
- RESTful API endpoints for hardware terminal
- Face and fingerprint verification
- Automatic attendance logging
- Real-time exam status checking

## 🏗️ Architecture

### Backend (Flask + Firebase)
- **Framework:** Flask with Firebase Firestore
- **Database:** Firebase Firestore (NoSQL)
- **Authentication:** Firebase Auth (ready for implementation)
- **API:** RESTful endpoints with CORS support
- **File Structure:**
  ```
  sva-backend/
  ├── src/
  │   ├── models/              # Firebase data models
  │   ├── routes/              # API endpoints
  │   ├── firebase_config.py   # Firebase configuration
  │   └── main.py             # Flask application entry point
  ├── venv/                   # Python virtual environment
  └── requirements.txt        # Python dependencies
  ```

### Frontend (React + Tailwind CSS)
- **Framework:** React 18 with Vite
- **UI Library:** shadcn/ui components
- **Styling:** Tailwind CSS
- **Icons:** Lucide React
- **File Structure:**
  ```
  sva-frontend/
  ├── src/
  │   ├── components/         # React components
  │   │   ├── Dashboard.jsx
  │   │   ├── StudentManagement.jsx
  │   │   ├── CourseManagement.jsx
  │   │   └── AttendanceTracking.jsx
  │   └── App.jsx            # Main application component
  ├── package.json           # Node.js dependencies
  └── vite.config.js        # Vite configuration
  ```

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Backend Framework | Flask | RESTful API server |
| Database | Firebase Firestore | NoSQL document database |
| Frontend Framework | React 18 | User interface |
| Build Tool | Vite | Fast development and building |
| UI Components | shadcn/ui | Pre-built accessible components |
| Styling | Tailwind CSS | Utility-first CSS framework |
| Icons | Lucide React | Beautiful icon library |
| HTTP Client | Fetch API | API communication |

## 📦 Installation & Setup

### Prerequisites
- Node.js 18+ and pnpm/npm
- Python 3.11+
- Firebase project with Firestore enabled

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd sva-project
   ```

2. **Backend Setup**
   ```bash
   cd sva-backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Firebase Configuration**
   - Create Firebase project at [Firebase Console](https://console.firebase.google.com/)
   - Enable Firestore Database
   - Generate service account key and save as `serviceAccountKey.json`
   - See `FIREBASE_SETUP.md` for detailed instructions

4. **Frontend Setup**
   ```bash
   cd sva-frontend
   pnpm install  # or npm install
   ```

5. **Start Development Servers**
   
   Backend:
   ```bash
   cd sva-backend && source venv/bin/activate && python src/main.py
   ```
   
   Frontend:
   ```bash
   cd sva-frontend && pnpm run dev --host
   ```

6. **Access the Application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5000/api

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | Complete API reference with examples |
| [FIREBASE_SETUP.md](sva-backend/FIREBASE_SETUP.md) | Firebase configuration guide |
| [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) | Production deployment instructions |

## 🔌 API Endpoints

### Students
- `GET /api/students` - Get all students
- `POST /api/students` - Create new student
- `GET /api/students/{id}` - Get student by ID
- `PUT /api/students/{id}` - Update student
- `DELETE /api/students/{id}` - Delete student
- `POST /api/students/enroll` - Enroll in course
- `POST /api/verify-face` - Verify student face (Arduino)
- `POST /api/verify-fingerprint` - Verify fingerprint (Arduino)

### Courses
- `GET /api/courses` - Get all courses
- `POST /api/courses` - Create new course
- `GET /api/courses/{id}` - Get course by ID
- `PUT /api/courses/{id}` - Update course
- `DELETE /api/courses/{id}` - Delete course
- `GET /api/courses/today` - Get today's courses
- `GET /api/exam-today` - Get current exam (Arduino)

### Attendance
- `GET /api/attendance` - Get all attendance logs
- `POST /api/attendance` - Log attendance
- `GET /api/attendance/course/{id}` - Get course attendance
- `GET /api/attendance/export/csv` - Export CSV
- `POST /api/log-attendance` - Log attendance (Arduino)

## 🎯 Arduino Integration

The system provides dedicated endpoints for Arduino terminal integration:

```cpp
// Example Arduino HTTP requests
GET /api/exam-today           // Check current exam
POST /api/verify-face         // Verify student face
POST /api/verify-fingerprint  // Verify fingerprint
POST /api/log-attendance      // Log successful verification
```

## 🚀 Deployment

### Development
```bash
# Backend
cd sva-backend && source venv/bin/activate && python src/main.py

# Frontend
cd sva-frontend && pnpm run dev --host
```

### Production
See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for comprehensive deployment options:
- Render (recommended)
- Vercel + Render
- Self-hosted with Docker
- Firebase Hosting

## 🔒 Security Features

- Firebase Firestore security rules
- CORS configuration
- Input validation and sanitization
- Error handling and logging
- Environment variable management

## 📱 Responsive Design

The dashboard is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile devices
- Arduino terminal displays

## 🧪 Testing

### Manual Testing
- All CRUD operations tested
- API endpoints validated
- Frontend components verified
- Cross-browser compatibility checked

### Automated Testing
Ready for implementation:
- Unit tests for API endpoints
- Integration tests for database operations
- Frontend component testing
- End-to-end testing

## 🔧 Configuration

### Environment Variables

Backend (.env):
```env
FLASK_ENV=production
FIREBASE_SERVICE_ACCOUNT_PATH=serviceAccountKey.json
CORS_ORIGINS=https://yourdomain.com
```

Frontend (.env):
```env
VITE_API_URL=https://your-backend-url.com/api
```

## 📊 Database Schema

### Students Collection
```json
{
  "student_id": "string (unique)",
  "name": "string",
  "class_name": "string",
  "department": "string",
  "faculty": "string",
  "photo_url": "string (optional)",
  "fingerprint_template_id": "number (optional)",
  "enrolled_courses": ["array of course_ids"],
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Courses Collection
```json
{
  "course_id": "string (unique)",
  "name": "string",
  "department": "string",
  "exam_date": "string (YYYY-MM-DD)",
  "exam_time": "string (HH:MM)",
  "venue": "string (optional)",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Attendance Logs Collection
```json
{
  "student_id": "string",
  "course_id": "string",
  "timestamp": "timestamp",
  "verification_method": "string",
  "status": "string",
  "notes": "string (optional)",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
1. Check the documentation files
2. Review the API documentation
3. Check Firebase setup guide
4. Create an issue in the repository

## 🔮 Future Enhancements

- Real-time notifications
- Advanced analytics and reporting
- Mobile app for administrators
- Biometric integration improvements
- Multi-language support
- Advanced security features
- Automated backup system
- Performance monitoring

## 📈 Performance

- Optimized Firebase queries
- Efficient React component rendering
- Lazy loading for large datasets
- Responsive design for all devices
- Fast API response times

---

**Built with ❤️ for educational institutions and examination management.**


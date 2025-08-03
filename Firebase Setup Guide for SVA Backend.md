# Firebase Setup Guide for SVA Backend

## Prerequisites

1. **Firebase Project**: Create a new Firebase project at [Firebase Console](https://console.firebase.google.com/)
2. **Firestore Database**: Enable Firestore Database in your Firebase project
3. **Service Account**: Generate a service account key for server-side access

## Setup Steps

### 1. Create Firebase Project
1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Create a project"
3. Enter project name (e.g., "sva-student-verification")
4. Follow the setup wizard

### 2. Enable Firestore Database
1. In your Firebase project, go to "Firestore Database"
2. Click "Create database"
3. Choose "Start in test mode" for development
4. Select a location for your database

### 3. Generate Service Account Key
1. Go to Project Settings (gear icon) → Service accounts
2. Click "Generate new private key"
3. Download the JSON file
4. Rename it to `serviceAccountKey.json`
5. Place it in the `sva-backend` directory (same level as `src/`)

### 4. Update Firebase Configuration
1. Open `src/firebase_config.py`
2. Uncomment the service account key lines:
   ```python
   cred = credentials.Certificate('serviceAccountKey.json')
   firebase_admin.initialize_app(cred)
   ```
3. Comment out the ApplicationDefault() lines

### 5. Security Rules (Optional for Development)
For development, you can use these Firestore rules:
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if true;
    }
  }
}
```

**Important**: Change these rules for production!

## Environment Variables (Alternative)
Instead of using a service account key file, you can set environment variables:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/serviceAccountKey.json"
```

## Collections Structure

The application will create these Firestore collections:

### students
```json
{
  "student_id": "string",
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

### courses
```json
{
  "course_id": "string",
  "name": "string",
  "department": "string",
  "exam_date": "string (YYYY-MM-DD)",
  "exam_time": "string (HH:MM)",
  "venue": "string (optional)",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### attendance_logs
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

## Testing the Setup

1. Start the Flask server:
   ```bash
   cd sva-backend
   source venv/bin/activate
   python src/main.py
   ```

2. Test the API endpoints:
   ```bash
   # Test students endpoint
   curl http://localhost:5000/api/students
   
   # Create a test student
   curl -X POST http://localhost:5000/api/students \
     -H "Content-Type: application/json" \
     -d '{"student_id":"TEST001","name":"Test Student","class_name":"CS101","department":"Computer Science","faculty":"Engineering"}'
   ```

## Troubleshooting

1. **Firebase initialization failed**: Check your service account key path and permissions
2. **Permission denied**: Verify your Firestore security rules
3. **Module not found**: Make sure all dependencies are installed with `pip install -r requirements.txt`

## Next Steps

After Firebase is set up:
1. Test all API endpoints
2. Set up the React frontend
3. Integrate with Arduino hardware
4. Deploy to production with proper security rules


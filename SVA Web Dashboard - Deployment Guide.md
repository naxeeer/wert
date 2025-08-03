# SVA Web Dashboard - Deployment Guide

## Overview

This guide covers the complete deployment process for the Student Verification Assistant (SVA) Web Dashboard, including both backend (Flask + Firebase) and frontend (React) components.

## Prerequisites

- Node.js 18+ and npm/pnpm
- Python 3.11+
- Firebase project with Firestore enabled
- Firebase service account key

## Project Structure

```
sva-project/
├── sva-backend/          # Flask backend with Firebase
│   ├── src/
│   │   ├── models/       # Firebase models
│   │   ├── routes/       # API endpoints
│   │   ├── firebase_config.py
│   │   └── main.py
│   ├── venv/            # Python virtual environment
│   ├── requirements.txt
│   └── FIREBASE_SETUP.md
├── sva-frontend/        # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
├── API_DOCUMENTATION.md
└── DEPLOYMENT_GUIDE.md
```

## Backend Setup (Flask + Firebase)

### 1. Environment Setup

```bash
cd sva-backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Firebase Configuration

1. Create a Firebase project at [Firebase Console](https://console.firebase.google.com/)
2. Enable Firestore Database
3. Generate service account key:
   - Go to Project Settings → Service accounts
   - Click "Generate new private key"
   - Save as `serviceAccountKey.json` in `sva-backend/` directory

4. Update `src/firebase_config.py`:
   ```python
   # Uncomment these lines:
   cred = credentials.Certificate('serviceAccountKey.json')
   firebase_admin.initialize_app(cred)
   
   # Comment out:
   # cred = credentials.ApplicationDefault()
   ```

### 3. Test Backend

```bash
cd sva-backend
source venv/bin/activate
python src/main.py
```

Backend will run on `http://localhost:5000`

### 4. Test API Endpoints

```bash
# Test students endpoint
curl http://localhost:5000/api/students

# Create a test student
curl -X POST http://localhost:5000/api/students \
  -H "Content-Type: application/json" \
  -d '{"student_id":"TEST001","name":"Test Student","class_name":"CS101","department":"Computer Science","faculty":"Engineering"}'
```

## Frontend Setup (React)

### 1. Install Dependencies

```bash
cd sva-frontend
pnpm install  # or npm install
```

### 2. Development Server

```bash
pnpm run dev --host  # or npm run dev -- --host
```

Frontend will run on `http://localhost:5173`

### 3. Build for Production

```bash
pnpm run build  # or npm run build
```

Built files will be in `dist/` directory.

## Full-Stack Integration

### 1. Build Frontend

```bash
cd sva-frontend
pnpm run build
```

### 2. Copy Frontend to Backend

```bash
# Copy built frontend to Flask static directory
cp -r sva-frontend/dist/* sva-backend/src/static/
```

### 3. Run Integrated Application

```bash
cd sva-backend
source venv/bin/activate
python src/main.py
```

Access the full application at `http://localhost:5000`

## Production Deployment

### Option 1: Deploy to Render

#### Backend Deployment

1. Create a new Web Service on [Render](https://render.com)
2. Connect your GitHub repository
3. Configure build settings:
   - **Build Command:** `cd sva-backend && pip install -r requirements.txt`
   - **Start Command:** `cd sva-backend && python src/main.py`
   - **Environment:** Python 3.11

4. Add environment variables:
   - Upload your `serviceAccountKey.json` content as `FIREBASE_SERVICE_ACCOUNT`
   - Update `firebase_config.py` to use environment variable

#### Frontend Integration

1. Build frontend locally:
   ```bash
   cd sva-frontend && pnpm run build
   ```

2. Copy to backend static directory:
   ```bash
   cp -r sva-frontend/dist/* sva-backend/src/static/
   ```

3. Commit and push changes

### Option 2: Deploy to Vercel (Frontend) + Render (Backend)

#### Backend on Render
Follow the backend deployment steps above.

#### Frontend on Vercel

1. Create a new project on [Vercel](https://vercel.com)
2. Connect your GitHub repository
3. Set build settings:
   - **Framework Preset:** Vite
   - **Root Directory:** `sva-frontend`
   - **Build Command:** `pnpm run build`
   - **Output Directory:** `dist`

4. Add environment variable:
   - `VITE_API_URL`: Your backend URL from Render

5. Update frontend API calls to use `process.env.VITE_API_URL`

### Option 3: Self-Hosted

#### Using Docker (Recommended)

Create `Dockerfile` in project root:

```dockerfile
# Multi-stage build
FROM node:18-alpine AS frontend-build
WORKDIR /app/frontend
COPY sva-frontend/package*.json ./
RUN npm install
COPY sva-frontend/ ./
RUN npm run build

FROM python:3.11-slim AS backend
WORKDIR /app
COPY sva-backend/requirements.txt ./
RUN pip install -r requirements.txt
COPY sva-backend/ ./
COPY --from=frontend-build /app/frontend/dist ./src/static/
EXPOSE 5000
CMD ["python", "src/main.py"]
```

Build and run:
```bash
docker build -t sva-dashboard .
docker run -p 5000:5000 -v $(pwd)/serviceAccountKey.json:/app/serviceAccountKey.json sva-dashboard
```

## Environment Variables

### Backend (.env file)

```env
FLASK_ENV=production
FIREBASE_SERVICE_ACCOUNT_PATH=serviceAccountKey.json
CORS_ORIGINS=https://yourdomain.com
```

### Frontend (.env file)

```env
VITE_API_URL=https://your-backend-url.com/api
```

## Security Considerations

### Firebase Security Rules

Update Firestore security rules for production:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Allow read/write access to authenticated users only
    match /{document=**} {
      allow read, write: if request.auth != null;
    }
  }
}
```

### CORS Configuration

Update CORS settings in production:

```python
# In main.py
CORS(app, origins=['https://yourdomain.com'])
```

### HTTPS

Always use HTTPS in production for secure communication.

## Arduino Integration

The Arduino terminal can communicate with the deployed API using these endpoints:

```cpp
// Arduino code example
String apiUrl = "https://your-backend-url.com/api";

// Get current exam
GET /exam-today

// Verify student
POST /verify-face
POST /verify-fingerprint

// Log attendance
POST /log-attendance
```

## Monitoring and Maintenance

### Health Checks

Add health check endpoint:

```python
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()})
```

### Logging

Configure proper logging for production:

```python
import logging
logging.basicConfig(level=logging.INFO)
```

### Database Backup

Set up regular Firestore backups through Firebase Console.

## Troubleshooting

### Common Issues

1. **Firebase Connection Error**
   - Check service account key path
   - Verify Firestore is enabled
   - Check network connectivity

2. **CORS Errors**
   - Update CORS configuration
   - Check frontend API URL

3. **Build Failures**
   - Check Node.js version compatibility
   - Clear node_modules and reinstall
   - Check Python version and dependencies

### Support

For issues and support:
1. Check API documentation
2. Review Firebase setup guide
3. Check application logs
4. Verify environment configuration

## Performance Optimization

### Frontend
- Enable gzip compression
- Use CDN for static assets
- Implement lazy loading

### Backend
- Add Redis caching
- Implement connection pooling
- Use Firebase connection pooling

### Database
- Optimize Firestore queries
- Use composite indexes
- Implement pagination

## Scaling Considerations

- Use Firebase Functions for serverless scaling
- Implement load balancing for multiple instances
- Consider Firebase Hosting for frontend
- Use Firebase Auth for user management


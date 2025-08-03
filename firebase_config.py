import firebase_admin
from firebase_admin import credentials, firestore, auth
import os
import json

# Initialize Firebase Admin SDK
def initialize_firebase():
    """Initialize Firebase Admin SDK with service account key"""
    
    # For development, you can use a service account key file
    # In production, use environment variables or other secure methods
    
    # Check if Firebase is already initialized
    if not firebase_admin._apps:
        # Option 1: Use service account key file (for development)
        # Uncomment and provide your service account key file path
        # cred = credentials.Certificate('path/to/serviceAccountKey.json')
        
        # Option 2: Use default credentials (for production/cloud deployment)
        # This works when running on Google Cloud or with GOOGLE_APPLICATION_CREDENTIALS env var
        try:
            cred = credentials.ApplicationDefault()
            firebase_admin.initialize_app(cred)
        except Exception as e:
            print(f"Firebase initialization failed: {e}")
            # Fallback: Initialize without credentials for testing
            # Note: This won't work for actual Firebase operations
            firebase_admin.initialize_app()
    
    return firestore.client()

# Get Firestore client
def get_firestore_client():
    """Get Firestore client instance"""
    if not firebase_admin._apps:
        initialize_firebase()
    return firestore.client()

# Get Auth client
def get_auth_client():
    """Get Firebase Auth client instance"""
    if not firebase_admin._apps:
        initialize_firebase()
    return auth


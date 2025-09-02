#!/usr/bin/env python3
"""
Google Classroom API Integration Tool
Access course materials, assignments, and export data from Google Classroom.
"""

import os
import sys
import pickle
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import pandas as pd

# Google Classroom API Scopes
SCOPES = [
    'https://www.googleapis.com/auth/classroom.courses.readonly',
    'https://www.googleapis.com/auth/classroom.rosters.readonly',
    'https://www.googleapis.com/auth/classroom.profile.emails',
    'https://www.googleapis.com/auth/classroom.topics.readonly',
    'https://www.googleapis.com/auth/classroom.announcements.readonly',
    'https://www.googleapis.com/auth/classroom.student-submissions.me.readonly',
    'https://www.googleapis.com/auth/classroom.courseworkmaterials.readonly',
    'https://www.googleapis.com/auth/drive.readonly'
]

class GoogleClassroomAPI:
    """Google Classroom API client for accessing course content."""
    
    def __init__(self, credentials_path: str = 'credentials.json', token_path: str = 'token.pickle'):
        """
        Initialize the Google Classroom API client.
        
        Args:
            credentials_path: Path to the credentials.json file from Google Cloud Console
            token_path: Path to store the authentication token
        """
        self.credentials_path = credentials_path
        self.token_path = token_path
        self.service = None
        self.drive_service = None
        self.authenticate()
    
    def authenticate(self):
        """Authenticate with Google Classroom API."""
        creds = None
        
        # The file token.pickle stores the user's access and refresh tokens.
        if os.path.exists(self.token_path):
            with open(self.token_path, 'rb') as token:
                creds = pickle.load(token)
        
        # If there are no (valid) credentials available, let the user log in.
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_path):
                    raise FileNotFoundError(
                        f"Credentials file '{self.credentials_path}' not found. "
                        "Please download it from Google Cloud Console."
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open(self.token_path, 'wb') as token:
                pickle.dump(creds, token)
        
        self.service = build('classroom', 'v1', credentials=creds)
        self.drive_service = build('drive', 'v3', credentials=creds)
        print("✅ Successfully authenticated with Google Classroom API")
    
    def get_courses(self) -> List[Dict[str, Any]]:
        """Get all courses the user has access to."""
        try:
            courses = []
            page_token = None
            
            while True:
                response = self.service.courses().list(
                    pageToken=page_token,
                    pageSize=20
                ).execute()
                
                courses.extend(response.get('courses', []))
                page_token = response.get('nextPageToken')
                
                if not page_token:
                    break
            
            print(f"📚 Found {len(courses)} courses")
            return courses
            
        except HttpError as error:
            print(f"❌ Error getting courses: {error}")
            return []
    
    def get_course_work(self, course_id: str) -> List[Dict[str, Any]]:
        """Get all coursework for a specific course."""
        try:
            coursework = []
            page_token = None
            
            while True:
                response = self.service.courses().courseWork().list(
                    courseId=course_id,
                    pageToken=page_token,
                    pageSize=20
                ).execute()
                
                coursework.extend(response.get('courseWork', []))
                page_token = response.get('nextPageToken')
                
                if not page_token:
                    break
            
            return coursework
            
        except HttpError as error:
            print(f"❌ Error getting coursework for course {course_id}: {error}")
            return []
    
    def get_course_materials(self, course_id: str) -> List[Dict[str, Any]]:
        """Get course materials for a specific course."""
        try:
            materials = []
            page_token = None
            
            while True:
                response = self.service.courses().courseWorkMaterials().list(
                    courseId=course_id,
                    pageToken=page_token,
                    pageSize=20
                ).execute()
                
                materials.extend(response.get('courseWorkMaterial', []))
                page_token = response.get('nextPageToken')
                
                if not page_token:
                    break
            
            return materials
            
        except HttpError as error:
            print(f"❌ Error getting course materials: {error}")
            return []
    
    def get_announcements(self, course_id: str) -> List[Dict[str, Any]]:
        """Get announcements for a specific course."""
        try:
            announcements = []
            page_token = None
            
            while True:
                response = self.service.courses().announcements().list(
                    courseId=course_id,
                    pageToken=page_token,
                    pageSize=20
                ).execute()
                
                announcements.extend(response.get('announcements', []))
                page_token = response.get('nextPageToken')
                
                if not page_token:
                    break
            
            return announcements
            
        except HttpError as error:
            print(f"❌ Error getting announcements: {error}")
            return []
    
    def find_courses_by_keywords(self, keywords: List[str]) -> List[Dict[str, Any]]:
        """Find courses matching specific keywords."""
        courses = self.get_courses()
        matching_courses = []
        
        print(f"\n🔍 Searching {len(courses)} courses for keywords: {', '.join(keywords)}")
        
        for course in courses:
            course_name = course.get('name', '').lower()
            course_description = course.get('description', '').lower()
            course_section = course.get('section', '').lower()
            
            # Check if any keywords match
            for keyword in keywords:
                if (keyword.lower() in course_name or 
                    keyword.lower() in course_description or 
                    keyword.lower() in course_section):
                    print(f"  ✅ Found: '{course.get('name', 'No name')}' - matched '{keyword}'")
                    matching_courses.append(course)
                    break
        
        return matching_courses
    
    def export_course_data(self, course_id: str, output_dir: str = 'classroom_data'):
        """Export comprehensive data for a specific course."""
        os.makedirs(output_dir, exist_ok=True)
        
        # Get course details
        try:
            course = self.service.courses().get(id=course_id).execute()
        except HttpError as error:
            print(f"❌ Error getting course details: {error}")
            return
        
        print(f"📤 Exporting data for: {course.get('name', course_id)}")
        
        # Get all data
        coursework = self.get_course_work(course_id)
        materials = self.get_course_materials(course_id)
        announcements = self.get_announcements(course_id)
        
        # Create course summary
        course_summary = {
            'course_id': course_id,
            'course_name': course.get('name', ''),
            'course_description': course.get('description', ''),
            'course_section': course.get('section', ''),
            'course_room': course.get('room', ''),
            'course_owner_id': course.get('ownerId', ''),
            'course_creation_time': course.get('creationTime', ''),
            'course_update_time': course.get('updateTime', ''),
            'total_coursework': len(coursework),
            'total_materials': len(materials),
            'total_announcements': len(announcements),
            'export_timestamp': datetime.now().isoformat()
        }
        
        # Save all data
        filename_base = f"course_{course_id}"
        
        with open(os.path.join(output_dir, f'{filename_base}_summary.json'), 'w') as f:
            json.dump(course_summary, f, indent=2)
        
        if coursework:
            with open(os.path.join(output_dir, f'{filename_base}_coursework.json'), 'w') as f:
                json.dump(coursework, f, indent=2)
        
        if materials:
            with open(os.path.join(output_dir, f'{filename_base}_materials.json'), 'w') as f:
                json.dump(materials, f, indent=2)
        
        if announcements:
            with open(os.path.join(output_dir, f'{filename_base}_announcements.json'), 'w') as f:
                json.dump(announcements, f, indent=2)
        
        print(f"✅ Exported data for: {course.get('name', course_id)}")
    
    def create_assignments_csv(self, course_ids: List[str] = None, output_file: str = 'assignments.csv'):
        """Create a CSV summary of assignments from specified courses."""
        if course_ids is None:
            courses = self.get_courses()
            course_ids = [course['id'] for course in courses]
        
        all_assignments = []
        
        for course_id in course_ids:
            # Get course info
            try:
                course = self.service.courses().get(id=course_id).execute()
                course_name = course.get('name', 'Unknown Course')
            except HttpError:
                course_name = f'Course {course_id}'
            
            coursework = self.get_course_work(course_id)
            
            for assignment in coursework:
                due_date = assignment.get('dueDate', {})
                due_date_str = ""
                if due_date:
                    try:
                        due_date_str = f"{due_date.get('year', '')}-{due_date.get('month', ''):02d}-{due_date.get('day', ''):02d}"
                    except:
                        pass
                
                assignment_data = {
                    'course_id': course_id,
                    'course_name': course_name,
                    'assignment_id': assignment.get('id', ''),
                    'title': assignment.get('title', ''),
                    'description': assignment.get('description', ''),
                    'work_type': assignment.get('workType', ''),
                    'due_date': due_date_str,
                    'max_points': assignment.get('maxPoints', ''),
                    'state': assignment.get('state', ''),
                    'creation_time': assignment.get('creationTime', ''),
                    'update_time': assignment.get('updateTime', '')
                }
                all_assignments.append(assignment_data)
        
        if all_assignments:
            df = pd.DataFrame(all_assignments)
            df.to_csv(output_file, index=False)
            print(f"✅ Created assignments CSV: {output_file}")
            print(f"📊 Total assignments: {len(all_assignments)}")
        else:
            print("⚠️ No assignments found")

def main():
    """Main function demonstrating the API usage."""
    print("🚀 Google Classroom API Tool")
    print("=" * 40)
    
    try:
        # Initialize the API client
        classroom = GoogleClassroomAPI()
        
        # Get all courses
        courses = classroom.get_courses()
        
        if not courses:
            print("❌ No courses found. Check your access permissions.")
            return
        
        # Display course information
        print("\n📚 Available Courses:")
        for i, course in enumerate(courses, 1):
            print(f"  {i}. {course.get('name', 'Unknown')} (ID: {course['id']})")
            if course.get('description'):
                desc = course['description'][:100] + "..." if len(course['description']) > 100 else course['description']
                print(f"     Description: {desc}")
        
        # Demo: Export data for first course
        if courses:
            print(f"\n📤 Exporting data for first course...")
            classroom.export_course_data(courses[0]['id'])
        
        # Demo: Create assignments CSV for all courses
        print(f"\n📊 Creating assignments summary...")
        classroom.create_assignments_csv()
        
        print("\n✅ Demo complete! Check the generated files.")
        print("\n💡 Next steps:")
        print("   • Modify the keywords in find_courses_by_keywords() to find specific courses")
        print("   • Use export_course_data() for courses you want to analyze")
        print("   • Customize the CSV export for your specific needs")
        
    except FileNotFoundError as e:
        print(f"❌ {e}")
        print("\n📋 Setup Instructions:")
        print("1. Go to Google Cloud Console (https://console.cloud.google.com/)")
        print("2. Create a new project or select existing one")
        print("3. Enable the Google Classroom API and Google Drive API")
        print("4. Create credentials (OAuth 2.0 Client ID for Desktop)")
        print("5. Download the credentials.json file")
        print("6. Place it in the same directory as this script")
        print("7. Run the script again")
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == '__main__':
    main()
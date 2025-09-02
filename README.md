# Google Classroom API Tool

A simple Python tool to access Google Classroom courses, download materials, and export data programmatically.

## What This Does

- **Access Your Courses**: Get all Google Classroom courses you have access to
- **Download Materials**: Retrieve course materials, assignments, and announcements
- **Export Data**: Save course information as JSON and CSV files for analysis
- **Search Courses**: Find specific courses using keywords

## Quick Setup

### 1. Clone and Install
```bash
git clone <this-repo>
cd google-classroom-api-tool
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Google API Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select existing)
3. **Enable APIs**:
   - Google Classroom API
   - Google Drive API
4. **Create Credentials**:
   - Go to "Credentials" → "Create Credentials" → "OAuth 2.0 Client ID"
   - Choose "Desktop application"
   - Download the JSON file
5. **Rename the file to `credentials.json`** and put it in this directory

### 3. Run It
```bash
python classroom_api.py
```

On first run, it will:
- Open your browser for Google authentication
- Discover all your courses
- Export sample data

## What You Get

### Files Created:
- `classroom_data/` - Exported course data
- `assignments.csv` - All assignments in spreadsheet format
- `course_<ID>_summary.json` - Course overview
- `course_<ID>_coursework.json` - All assignments and materials
- `course_<ID>_materials.json` - Course materials with Drive links
- `course_<ID>_announcements.json` - Course announcements

### Data Includes:
- Course names, descriptions, and metadata
- Assignment titles, due dates, and point values
- Material attachments and Drive file links
- Announcements and important updates

## Customization Examples

### Find Courses by Keywords
```python
from classroom_api import GoogleClassroomAPI

classroom = GoogleClassroomAPI()

# Find courses containing specific terms
energy_courses = classroom.find_courses_by_keywords(['energy', 'climate', 'sustainability'])
for course in energy_courses:
    print(f"Found: {course['name']}")
```

### Export Specific Courses
```python
# Export data for specific course IDs
my_course_ids = ['123456789', '987654321']
for course_id in my_course_ids:
    classroom.export_course_data(course_id)
```

### Create Custom CSV
```python
# Create assignments CSV for specific courses only
classroom.create_assignments_csv(
    course_ids=['123456789'], 
    output_file='my_assignments.csv'
)
```

## Common Use Cases

### For Students:
- Track assignment due dates across all courses
- Download course materials for offline access
- Create study schedules based on assignment workload

### For Educators:
- Backup course content and structure
- Analyze assignment distribution and timing
- Export student-facing materials for sharing

### For Researchers:
- Study course design patterns
- Analyze assignment structures across programs
- Track course evolution over time

## Troubleshooting

### Authentication Issues:
- **"Credentials file not found"**: Make sure `credentials.json` is in the same directory
- **"Access denied"**: Check that you enabled the required APIs in Google Cloud Console
- **"Scope mismatch"**: Delete `token.pickle` and re-authenticate

### Permission Issues:
- **"Insufficient permissions"**: Make sure you're enrolled in the courses you're trying to access
- **"Drive access denied"**: Some course materials may be restricted

### API Limits:
- **Rate limiting**: The tool includes automatic pagination to handle large datasets
- **Quota exceeded**: Google Classroom API has daily quotas; try again later

## Security Notes

- **`credentials.json`**: Contains your app credentials (safe to commit)
- **`token.pickle`**: Contains your access token (DO NOT commit to version control)
- The tool only requests **read-only** access to your courses

## What This Tool Can't Do

- Modify or create course content (read-only access)
- Access courses you're not enrolled in
- Download private files you don't have permission to view

## Dependencies

- `google-api-python-client` - Google API access
- `google-auth-oauthlib` - OAuth authentication
- `pandas` - CSV export functionality
- Python 3.7+

## Contributing

This is a simple tool focused on core functionality. Feel free to:
- Fork for your specific needs
- Add features for your use case
- Submit issues if you find bugs

---

**Note**: This tool uses Google's official APIs and follows their terms of service. Make sure you comply with your institution's policies when accessing course data.
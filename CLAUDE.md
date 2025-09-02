# Google Classroom API Tool - Local Context

## Quick Start
- Main script: `classroom_api.py`
- Install dependencies: `pip install -r requirements.txt`
- Need `credentials.json` from Google Cloud Console
- Run: `python classroom_api.py`

## Key File Paths
- `classroom_api.py` - Main API client (tested and working)
- `requirements.txt` - Python dependencies (google-api-python-client, pandas, etc.)
- `.gitignore` - Excludes credentials, cache, data exports
- `README.md` - Complete setup guide for users

## Working Commands
- `python classroom_api.py` - Run main demo (discovers courses, exports data)
- Authentication handled automatically via OAuth 2.0 browser flow
- Exports to: `classroom_data/` directory and `assignments.csv`

## Data Flow
- Input: Google Cloud Console `credentials.json` 
- Processing: OAuth authentication → API calls → JSON/CSV export
- Output: Course data in `classroom_data/`, assignments in CSV format

## Gotchas
- Requires Google Classroom API and Google Drive API enabled in Google Cloud Console
- OAuth credentials must be "Desktop application" type
- `token.pickle` stores auth session (auto-generated, don't commit)
- First run opens browser for authentication
- Uses pandas for CSV export (required dependency)

## Dependencies
- `google-api-python-client` - Core Google API access
- `google-auth-oauthlib` - OAuth 2.0 authentication flow
- `pandas` - CSV data export functionality
- Python 3.7+ required
- Active Google account with Classroom access

## Authentication Setup
1. Google Cloud Console → Create project → Enable APIs
2. Credentials → OAuth 2.0 Client ID → Desktop application
3. Download JSON → Rename to `credentials.json`
4. Place in same directory as script
5. First run triggers browser OAuth flow

## GitHub Publication
- Successfully published to: https://github.com/tom-jard/google-classroom-api-tool
- Clean repo structure with proper .gitignore
- Complete README with setup instructions
- Ready for sharing with other developers

## Last Updated
- 2025-09-01: Initial publication to GitHub
- Successfully tested authentication and API calls
- Removed pandas compilation issues with flexible version requirements
- Configured git authentication via GitHub CLI
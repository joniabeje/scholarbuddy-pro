"""
Google Calendar integration for ScholarBuddy Pro
Adds scholarship deadlines to user's Google Calendar
"""

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import pickle
import os
from datetime import datetime, timedelta
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/calendar']

class GoogleCalendarService:
    """Service for managing Google Calendar operations"""
    
    def __init__(self):
        self.creds = None
        self.service = None
    
    def authenticate(self):
        """
        Authenticate with Google Calendar API
        Uses OAuth 2.0 flow with credentials.json file
        """
        # Token file stores user's access and refresh tokens
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                self.creds = pickle.load(token)
        
        # If credentials are invalid or don't exist, let user log in
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                logger.info("Refreshing expired credentials")
                self.creds.refresh(Request())
            else:
                if not os.path.exists('credentials.json'):
                    raise FileNotFoundError(
                        "credentials.json not found. Please download from Google Cloud Console."
                    )
                
                logger.info("Starting OAuth flow")
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            # Save credentials for next run
            with open('token.pickle', 'wb') as token:
                pickle.dump(self.creds, token)
                logger.info("Saved credentials to token.pickle")
        
        # Build the service
        self.service = build('calendar', 'v3', credentials=self.creds)
        logger.info("Successfully authenticated with Google Calendar")
        return self.service
    
    def get_priority_color(self, priority: str) -> str:
        """
        Map priority levels to Google Calendar color IDs
        
        Google Calendar color IDs:
        1: Lavender, 2: Sage, 3: Grape, 4: Flamingo, 5: Banana,
        6: Tangerine, 7: Peacock, 8: Graphite, 9: Blueberry, 10: Basil, 11: Tomato
        """
        color_map = {
            'green': '10',  # Basil (green)
            'yellow': '5',  # Banana (yellow)
            'gray': '8'     # Graphite (gray)
        }
        return color_map.get(priority.lower(), '8')
    
    def create_scholarship_event(self, scholarship: Dict, calendar_id: str = 'primary') -> Dict:
        """
        Create a single scholarship deadline event in Google Calendar
        
        Args:
            scholarship: Scholarship data including deadline, name, etc.
            calendar_id: Google Calendar ID (default: 'primary')
        
        Returns:
            Created event data from Google Calendar API
        """
        if not self.service:
            raise ValueError("Not authenticated. Call authenticate() first.")
        
        try:
            # Parse deadline date
            deadline_date = datetime.strptime(scholarship['deadline'], '%Y-%m-%d')
            
            # Create event data
            event = {
                'summary': scholarship.get('calendar_title', f"{scholarship['scholarship_name']} - DUE"),
                'description': self._format_event_description(scholarship),
                'start': {
                    'date': scholarship['deadline'],  # All-day event
                    'timeZone': 'America/New_York',
                },
                'end': {
                    'date': scholarship['deadline'],  # All-day event
                    'timeZone': 'America/New_York',
                },
                'colorId': self.get_priority_color(scholarship.get('priority', 'gray')),
                'reminders': {
                    'useDefault': False,
                    'overrides': [
                        {'method': 'email', 'minutes': 24 * 60 * 7},  # 1 week before
                        {'method': 'popup', 'minutes': 24 * 60 * 3},  # 3 days before
                        {'method': 'popup', 'minutes': 24 * 60},      # 1 day before
                    ],
                },
            }
            
            # Add event to calendar
            created_event = self.service.events().insert(
                calendarId=calendar_id,
                body=event
            ).execute()
            
            logger.info(f"Created event: {scholarship['scholarship_name']} ({scholarship['deadline']})")
            return created_event
        
        except Exception as e:
            logger.error(f"Error creating event for {scholarship.get('scholarship_name')}: {str(e)}")
            raise
    
    def _format_event_description(self, scholarship: Dict) -> str:
        """Format scholarship details into event description"""
        description_parts = [
            f"💰 Award Amount: {scholarship.get('amount', 'N/A')}",
            f"",
            f"📊 Priority Level: {scholarship.get('priority', 'N/A').upper()}",
            f"⚡ Effort Required: {scholarship.get('effort_level', 'N/A').upper()}",
            f"",
            f"✅ Why You're a Fit:",
            f"{scholarship.get('fit_reason', 'N/A')}",
            f"",
            f"📝 Requirements:",
            f"{scholarship.get('effort_description', 'N/A')}",
            f"",
            f"🎯 Next Action:",
            f"{scholarship.get('next_action', 'N/A')}",
            f"",
            f"🔗 Application Link:",
            f"{scholarship.get('url', 'N/A')}",
            f"",
            f"---",
            f"Added by ScholarBuddy Pro 🎓",
        ]
        return "\n".join(description_parts)
    
    def add_scholarships_to_calendar(self, scholarships: List[Dict], calendar_id: str = 'primary') -> Dict:
        """
        Add multiple scholarships to Google Calendar
        
        Args:
            scholarships: List of scholarship dictionaries
            calendar_id: Google Calendar ID (default: 'primary')
        
        Returns:
            Summary of created events
        """
        if not self.service:
            self.authenticate()
        
        results = {
            'success': [],
            'failed': [],
            'total': len(scholarships)
        }
        
        for scholarship in scholarships:
            try:
                event = self.create_scholarship_event(scholarship, calendar_id)
                results['success'].append({
                    'name': scholarship['scholarship_name'],
                    'event_id': event['id'],
                    'link': event.get('htmlLink')
                })
            except Exception as e:
                results['failed'].append({
                    'name': scholarship.get('scholarship_name', 'Unknown'),
                    'error': str(e)
                })
        
        logger.info(f"Added {len(results['success'])}/{results['total']} scholarships to calendar")
        return results

# Convenience function for API endpoint
def add_to_calendar(scholarships: List[Dict]) -> Dict:
    """
    Main function to add scholarships to Google Calendar
    
    Usage:
        results = add_to_calendar(scholarships_list)
    """
    calendar_service = GoogleCalendarService()
    calendar_service.authenticate()
    return calendar_service.add_scholarships_to_calendar(scholarships)

if __name__ == "__main__":
    # Test the calendar service
    logging.basicConfig(level=logging.INFO)
    
    # Sample scholarship for testing
    test_scholarship = {
        "scholarship_name": "Test Scholarship",
        "deadline": "2025-11-15",
        "priority": "green",
        "fit_reason": "Perfect match for your profile",
        "effort_level": "medium",
        "effort_description": "2 essays, 1 rec letter",
        "next_action": "Start essay draft",
        "calendar_title": "Test Scholarship - Application Due",
        "calendar_notes": "High priority - start ASAP",
        "url": "https://example.com",
        "amount": "$10,000"
    }
    
    try:
        result = add_to_calendar([test_scholarship])
        print(f"✅ Success! Added {len(result['success'])} events to calendar")
        if result['success']:
            print(f"📅 View event: {result['success'][0]['link']}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


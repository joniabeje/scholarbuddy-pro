"""
Calendar API endpoints for ScholarBuddy Pro
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict
import logging
from google_calendar import add_to_calendar

logger = logging.getLogger(__name__)

router = APIRouter()

class CalendarRequest(BaseModel):
    scholarships: List[Dict]

@router.post("/api/add-to-calendar")
async def add_scholarships_to_calendar(request: CalendarRequest):
    """
    Add matched scholarships to user's Google Calendar
    """
    try:
        logger.info(f"Attempting to add {len(request.scholarships)} scholarships to calendar")
        
        # Add scholarships to Google Calendar
        results = add_to_calendar(request.scholarships)
        
        return {
            "success": True,
            "message": f"Successfully added {len(results['success'])} out of {results['total']} scholarships to your calendar",
            "results": results
        }
    
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=400,
            detail="Google Calendar not configured. Please follow setup instructions in SETUP.md"
        )
    except Exception as e:
        logger.error(f"Error adding to calendar: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to add scholarships to calendar: {str(e)}"
        )


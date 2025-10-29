from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import os
import json
from typing import List, Dict, Optional
from datetime import datetime, timedelta
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="ScholarBuddy Pro API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class UserProfile(BaseModel):
    school: str
    major: str
    gpa: float
    ethnicity: str
    year: str
    interests: str

class ScholarshipMatch(BaseModel):
    scholarship_name: str
    deadline: str
    priority: str
    fit_reason: str
    effort_level: str
    effort_description: str
    next_action: str
    calendar_title: str
    calendar_notes: str
    url: str
    amount: str

# Hardcoded scholarship data for demo
SCHOLARSHIPS = [
    {
        "name": "Boeing STEM Scholarship",
        "eligibility": "Must be a Computer Science, Engineering, or Math major attending Howard University, Morgan State, FAMU, NCAT, or Grambling State with GPA of 3.5 or higher. Open to Black/African American students.",
        "deadline": "2025-11-15",
        "requirements": "2 essays (500 words each), 1 recommendation letter, transcript",
        "amount": "$10,000",
        "url": "https://boeing.com/scholarships"
    },
    {
        "name": "TMCF Leadership Scholarship",
        "eligibility": "Must attend an HBCU with GPA of 3.0 or higher. All majors welcome.",
        "deadline": "2025-12-01",
        "requirements": "1 essay (750 words), transcript, demonstration of leadership",
        "amount": "$5,000",
        "url": "https://tmcf.org/scholarships"
    },
    {
        "name": "UNCF STEM Scholars",
        "eligibility": "African American students majoring in STEM at any HBCU with GPA of 3.5+",
        "deadline": "2025-11-30",
        "requirements": "1 essay (500 words), 2 recommendation letters, transcript, resume",
        "amount": "$8,000",
        "url": "https://uncf.org/stem-scholars"
    },
    {
        "name": "Bold.org Essay Contest",
        "eligibility": "Open to all college students. Winners selected from essay pool.",
        "deadline": "2025-12-10",
        "requirements": "1 essay (300 words) on any topic",
        "amount": "$500",
        "url": "https://bold.org/contests"
    },
    {
        "name": "Google CS Capacity Award",
        "eligibility": "Computer Science students from underrepresented backgrounds. Must have 3.7+ GPA.",
        "deadline": "2025-11-20",
        "requirements": "Resume, transcript, 2 essays (400 words each), video introduction",
        "amount": "$15,000",
        "url": "https://google.com/edu/scholarships"
    },
    {
        "name": "ScholarshipOwl Random Drawing",
        "eligibility": "Any student enrolled in college. Random drawing.",
        "deadline": "2025-12-15",
        "requirements": "Profile completion only, no essays",
        "amount": "$1,000",
        "url": "https://scholarshipowl.com/random"
    },
    {
        "name": "Thurgood Marshall Achievement Award",
        "eligibility": "High-achieving students at public HBCUs with 3.8+ GPA, any major",
        "deadline": "2025-11-25",
        "requirements": "3 essays, 3 recommendation letters, leadership portfolio",
        "amount": "$12,000",
        "url": "https://tmcf.org/achievement"
    },
    {
        "name": "Microsoft Tuition Scholarship",
        "eligibility": "CS, CE, or related majors pursuing bachelor's degree. Preference for students from underrepresented communities. 3.0+ GPA",
        "deadline": "2025-12-05",
        "requirements": "Resume, transcript, 1 essay (500 words), video submission",
        "amount": "$20,000",
        "url": "https://microsoft.com/scholarships"
    }
]

# NVIDIA NIM Configuration
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "")
NVIDIA_NIM_ENDPOINT = "https://integrate.api.nvidia.com/v1/chat/completions"

def format_scholarships_for_prompt(scholarships: List[Dict]) -> str:
    """Format scholarship list for the Nemotron prompt"""
    formatted = []
    for i, s in enumerate(scholarships, 1):
        formatted.append(f"""
Scholarship {i}:
Name: {s['name']}
Eligibility: {s['eligibility']}
Deadline: {s['deadline']}
Requirements: {s['requirements']}
Award Amount: {s['amount']}
URL: {s['url']}
""")
    return "\n".join(formatted)

def generate_nemotron_prompt(profile: Dict, scholarships: List[Dict]) -> str:
    """Generate the prompt for Nemotron to analyze scholarships"""
    
    scholarship_text = format_scholarships_for_prompt(scholarships)
    
    prompt = f"""You are an intelligent scholarship matching agent. Your job is to analyze a student's profile against available scholarships and return structured data.

STUDENT PROFILE:
- School: {profile['school']}
- Major: {profile['major']}
- GPA: {profile['gpa']}
- Ethnicity/Demographics: {profile['ethnicity']}
- Year: {profile['year']}
- Interests: {profile['interests']}

AVAILABLE SCHOLARSHIPS:
{scholarship_text}

INSTRUCTIONS:
1. For each scholarship, determine if the student is eligible based on the requirements
2. Assign a priority level using these specific rules:
   - GREEN: Student is an ideal candidate (meets all specific criteria like exact major match, specific school list, GPA requirement, specific demographics). These are "must apply" scholarships where they're exactly who the scholarship wants.
   - YELLOW: Student is eligible but competition is broader (general criteria like "all majors", "any HBCU", etc.). Apply but don't overinvest time.
   - GRAY: Very general/lottery-based (vague requirements like "curious students", raffle-style, or low award amount for high effort). Low priority.
3. Evaluate effort required (essay count, recommendation letters, etc.) and assign effort_level as "low", "medium", or "high"

Return a JSON array with ONLY the scholarships they're eligible for. Each object must have these exact fields:
- scholarship_name: string (the scholarship name)
- deadline: string (YYYY-MM-DD format)
- priority: string (must be exactly "green", "yellow", or "gray")
- agent_reasoning: string (Step-by-step analysis in 3-4 sentences. e.g., "MATCHER AGENT: Checking eligibility - CS major ✅, Howard (on target list) ✅, GPA 3.96 > 3.5 ✅, demographics match ✅. All 4 criteria met → GREEN priority. COACH AGENT: Student's AI/robotics interests align perfectly with STEM focus.")
- fit_reason: string (brief summary: why they're a good fit, 1-2 sentences)
- effort_level: string (must be exactly "low", "medium", or "high")
- effort_description: string (what's required: essays, recs, etc.)
- estimated_hours: string (estimate total hours needed, e.g., "2-3 hours" - be VERY realistic, students often overestimate)
- time_breakdown: string (brief breakdown of time, e.g., "2 hours: 1 hour essay draft, 30 min revision, 30 min forms/docs")
- competition_level: string (must be "Low", "Medium", or "High")
- competition_reasoning: string (explain competition level with numbers/logic)
- essay_brainstorm: string (COACH AGENT OUTPUT: 3 specific talking points based on student's interests and scholarship focus, formatted as numbered list)
- document_checklist: array of strings (list of required documents)
- next_action: string (specific first step to take)
- calendar_title: string (brief title for calendar event)
- calendar_notes: string (details for calendar event)
- url: string (the scholarship application link)
- amount: string (the award amount)

CRITICAL INSTRUCTIONS: 
- Do NOT use <think> tags or any other XML tags
- Do NOT write explanatory text before or after the JSON
- Return ONLY a valid JSON array starting with [ and ending with ]
- Use double quotes for all strings
- Only include scholarships where the student meets the eligibility requirements
- Put ALL your reasoning inside the "agent_reasoning" field within the JSON

Start your response with [ and nothing else!

JSON OUTPUT:"""
    
    return prompt

def call_nemotron(prompt: str) -> str:
    """Call NVIDIA Nemotron via NIM API"""
    
    if not NVIDIA_API_KEY:
        logger.error("NVIDIA_API_KEY not set")
        raise ValueError("NVIDIA API key not configured")
    
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "nvidia/llama-3.3-nemotron-super-49b-v1.5",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,  # Lower for more consistent JSON output
        "max_tokens": 8000,  # Increased for detailed reasoning
        "top_p": 0.9
    }
    
    try:
        logger.info(f"Calling NVIDIA NIM API...")
        response = requests.post(NVIDIA_NIM_ENDPOINT, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        
        result = response.json()
        content = result["choices"][0]["message"]["content"]
        logger.info(f"Received response from Nemotron")
        
        return content
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error calling Nemotron API: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to call Nemotron API: {str(e)}")

def parse_nemotron_response(response: str) -> List[Dict]:
    """Parse and validate Nemotron's JSON response"""
    try:
        # Strip out <think> tags if they exist
        if '<think>' in response:
            # Remove everything before the first [
            response = response[response.find('['):]
        
        # Try to extract JSON if there's extra text
        start_idx = response.find('[')
        end_idx = response.rfind(']') + 1
        
        if start_idx == -1 or end_idx == 0:
            logger.error(f"No JSON array found in response. Response was: {response[:500]}")
            raise ValueError("No JSON array found in response")
        
        json_str = response[start_idx:end_idx]
        scholarships = json.loads(json_str)
        
        if not isinstance(scholarships, list):
            raise ValueError("Response is not a JSON array")
        
        logger.info(f"Successfully parsed {len(scholarships)} scholarships")
        return scholarships
    
    except json.JSONDecodeError as e:
        logger.error(f"JSON decode error: {str(e)}")
        logger.error(f"Response was: {response[:500]}")
        raise HTTPException(status_code=500, detail="Failed to parse Nemotron response as JSON")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "ScholarBuddy Pro API",
        "version": "1.0.0"
    }

@app.get("/api/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "nvidia_api_configured": bool(NVIDIA_API_KEY),
        "scholarships_loaded": len(SCHOLARSHIPS)
    }

@app.post("/api/match-scholarships")
async def match_scholarships(profile: UserProfile):
    """
    Main endpoint - matches scholarships to user profile using Nemotron
    """
    logger.info(f"Received profile: {profile.school}, {profile.major}, GPA: {profile.gpa}")
    
    try:
        # Generate prompt for Nemotron
        prompt = generate_nemotron_prompt(profile.dict(), SCHOLARSHIPS)
        
        # Call Nemotron
        nemotron_response = call_nemotron(prompt)
        
        # Parse JSON response
        scholarships_matched = parse_nemotron_response(nemotron_response)
        
        # Sort by deadline
        scholarships_matched.sort(key=lambda x: x.get('deadline', '9999-12-31'))
        
        return {
            "success": True,
            "profile": profile.dict(),
            "scholarships": scholarships_matched,
            "count": len(scholarships_matched),
            "message": f"Found {len(scholarships_matched)} scholarships matching your profile"
        }
    
    except Exception as e:
        logger.error(f"Error in match_scholarships: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/scholarships")
async def get_all_scholarships():
    """Get all available scholarships (for testing)"""
    return {
        "scholarships": SCHOLARSHIPS,
        "count": len(SCHOLARSHIPS)
    }

@app.post("/api/add-to-calendar")
async def add_scholarships_to_calendar(request: dict):
    """
    Add matched scholarships to user's Google Calendar
    """
    try:
        from google_calendar import add_to_calendar
        
        scholarships = request.get('scholarships', [])
        logger.info(f"Attempting to add {len(scholarships)} scholarships to calendar")
        
        # Add scholarships to Google Calendar
        results = add_to_calendar(scholarships)
        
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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


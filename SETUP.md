# ScholarBuddy Pro - Setup Guide

Complete setup instructions for getting ScholarBuddy Pro running end-to-end with NVIDIA NIM and Google Calendar integration.

---

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn
- A Google account
- NVIDIA Developer account

---

## Part 1: NVIDIA NIM API Setup

### Step 1: Get Your NVIDIA API Key

1. Go to [https://build.nvidia.com/](https://build.nvidia.com/)
2. Click **"Sign in"** and create an account (or log in)
3. Once logged in, navigate to the **"Get API Key"** section
4. Click **"Generate API Key"**
5. Copy your API key (it starts with `nvapi-...`)

### Step 2: Configure Backend

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a `.env` file:
```bash
touch .env
```

3. Add your NVIDIA API key to `.env`:
```
NVIDIA_API_KEY=nvapi-your-actual-key-here
```

**Important:** Never commit your `.env` file to git!

---

## Part 2: Google Calendar API Setup

### Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **"Create Project"** (top bar)
3. Name it "ScholarBuddy Pro" and click **Create**
4. Wait for the project to be created (check the notifications bell)

### Step 2: Enable Google Calendar API

1. In your project, go to **"APIs & Services" > "Library"**
2. Search for **"Google Calendar API"**
3. Click on it and click **"ENABLE"**

### Step 3: Configure OAuth Consent Screen

1. Go to **"APIs & Services" > "OAuth consent screen"**
2. Select **"External"** and click **Create**
3. Fill in the required fields:
   - **App name:** ScholarBuddy Pro
   - **User support email:** Your email
   - **Developer contact:** Your email
4. Click **"Save and Continue"**
5. On **Scopes** page, click **"Add or Remove Scopes"**
6. Search for `calendar` and select:
   - `https://www.googleapis.com/auth/calendar`
7. Click **"Update"** then **"Save and Continue"**
8. On **Test users**, click **"Add Users"** and add your Gmail address
9. Click **"Save and Continue"**

### Step 4: Create OAuth Credentials

1. Go to **"APIs & Services" > "Credentials"**
2. Click **"Create Credentials" > "OAuth client ID"**
3. Select **"Desktop app"** as application type
4. Name it "ScholarBuddy Desktop"
5. Click **Create**
6. You'll see a dialog with your credentials - click **"DOWNLOAD JSON"**
7. Save the downloaded file as `credentials.json` in your `backend/` folder

**Your backend folder should now have:**
- `credentials.json` (from Google Cloud)
- `.env` (with your NVIDIA API key)

---

## Part 3: Backend Installation

### Step 1: Create Virtual Environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Test the Backend

```bash
python main.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Test it by visiting: http://localhost:8000/api/health

You should see:
```json
{
  "status": "healthy",
  "nvidia_api_configured": true,
  "scholarships_loaded": 8
}
```

---

## Part 4: Frontend Installation

### Step 1: Navigate to Frontend

Open a **new terminal** (keep backend running), then:

```bash
cd frontend
```

### Step 2: Install Dependencies

```bash
npm install
```

### Step 3: Start the Frontend

```bash
npm start
```

The app should automatically open in your browser at http://localhost:3000

---

## Part 5: First Run & Google Calendar Authorization

### Step 1: Generate Scholarships

1. Fill out the profile form with your information:
   - School: e.g., "Howard University"
   - Major: e.g., "Computer Science"
   - GPA: e.g., "3.6"
   - Ethnicity: e.g., "Black / African American"
   - Year: e.g., "Sophomore"
   - Interests: e.g., "AI, robotics, community work"

2. Click **"Generate My Scholarship Plan"**

3. Wait for Nemotron to analyze (should take 5-10 seconds)

4. You'll see color-coded scholarships:
   - 🟢 **Green:** Must apply
   - 🟡 **Yellow:** Competitive
   - ⚪ **Gray:** Lottery/low priority

### Step 2: Add to Google Calendar (First Time)

1. Click **"Add All to Google Calendar"** button

2. A browser window will open asking you to sign in to Google

3. Select your Google account

4. You'll see a warning "Google hasn't verified this app"
   - Click **"Advanced"**
   - Click **"Go to ScholarBuddy Pro (unsafe)"**
   - This is safe because you created the app!

5. Review permissions and click **"Allow"**

6. The browser will show "The authentication flow has completed"

7. Go back to your app - scholarships should now be added to your calendar!

8. Check your Google Calendar - you'll see all deadlines with color-coding

### Step 3: Subsequent Uses

After first authorization, the backend saves your credentials in `token.pickle`. You won't need to authorize again unless you delete this file.

---

## 🎯 Usage Guide

### Understanding Priority Colors

**🟢 Green (Must Apply):**
- You match ALL specific criteria
- Example: CS major, HBCU on specific list, meets GPA
- High award amount, you're ideal candidate
- **Action:** Prioritize these - start immediately

**🟡 Yellow (Competitive):**
- You meet eligibility but criteria are broader
- Example: All majors welcome, any HBCU
- More applicants, more competition
- **Action:** Apply, but don't spend excessive time

**⚪ Gray (Low Priority):**
- Very general criteria or lottery-based
- Example: "Looking for curious students"
- Low award amount or high effort for low probability
- **Action:** Apply only if you have spare time

### Weekly Refresh (Future Feature)

In production, ScholarBuddy Pro would run weekly to:
- Scrape new scholarships from UNCF, TMCF, etc.
- Auto-match to your profile
- Add new deadlines to your calendar
- Send you a weekly summary email

For the hackathon demo, this is showcased as "future vision" but not implemented.

---

## 🔧 Troubleshooting

### Backend Issues

**Error: "NVIDIA_API_KEY not set"**
- Make sure `.env` file exists in `backend/` folder
- Check that it contains: `NVIDIA_API_KEY=nvapi-...`
- Restart the backend server

**Error: "Failed to call Nemotron API"**
- Verify your API key is valid at https://build.nvidia.com/
- Check your internet connection
- Make sure you're using the correct model name

**Error: "credentials.json not found"**
- Download OAuth credentials from Google Cloud Console
- Save as `credentials.json` in `backend/` folder
- Make sure the filename is exactly `credentials.json`

### Frontend Issues

**Error: "Failed to fetch scholarships"**
- Make sure backend is running on port 8000
- Check http://localhost:8000/api/health in your browser
- Look at backend terminal for error messages

**Calendar authorization keeps failing**
- Delete `token.pickle` from backend folder
- Try authorization process again
- Make sure you added yourself as a test user in OAuth consent screen

### Google Calendar Issues

**Scholarships not appearing in calendar**
- Check your primary Google Calendar at https://calendar.google.com
- Look for events on the deadline dates
- Events are all-day events with colored dots

**Authorization window won't close**
- This is normal - just close the browser tab manually
- Check your app - the calendar should still work

---

## 📁 Project Structure

```
nvidia hackathon/
├── backend/
│   ├── main.py                 # FastAPI server & Nemotron integration
│   ├── google_calendar.py      # Google Calendar service
│   ├── calendar_endpoint.py    # Calendar API endpoint
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Your API keys (create this)
│   ├── credentials.json        # Google OAuth credentials (download this)
│   └── token.pickle           # Generated after first auth (don't commit)
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js             # Main React component
│   │   ├── App.css            # Styling
│   │   ├── index.js           # React entry point
│   │   └── index.css
│   └── package.json
├── readme.md                   # Project concept & pitch
└── SETUP.md                    # This file
```

---

## 🚀 Demo Checklist

Before demoing to judges:

- [ ] Backend running without errors
- [ ] Frontend accessible at http://localhost:3000
- [ ] Test with a sample profile
- [ ] Verify scholarships appear color-coded
- [ ] Confirm calendar button works (already authorized)
- [ ] Have Google Calendar open in a tab to show events
- [ ] Prepare 30-second pitch (see readme.md)

---

## 🎤 Demo Script

**1. Introduction (30 seconds)**
"We built ScholarBuddy Pro - an AI agent that helps HBCU students find and track scholarships. Instead of spending hours on spreadsheets and missing deadlines, our agent powered by NVIDIA Nemotron does the work for you."

**2. Show Profile Input (30 seconds)**
"First, you tell us about yourself - your school, major, GPA, demographics. This takes 2 minutes."

**3. Show Nemotron Results (60 seconds)**
"Nemotron doesn't just find scholarships - it reasons about your fit. Green means you're exactly who they want - prioritize these. Yellow means competitive but realistic. Gray means lottery or low ROI. It's not just filtering - it's triaging your energy."

**4. Show Calendar Integration (30 seconds)**
"One click adds all deadlines to your Google Calendar, color-coded by priority. No more missed deadlines, no more spreadsheet hell."

**5. Impact Statement (30 seconds)**
"This matters because money shouldn't be gatekept by who has time to track deadlines. For HBCU and first-gen students especially, this agent turns scholarship hunting from a job into an automated process. And it keeps working - in production, it would run weekly to find new opportunities and update your calendar automatically."

---

## 🎓 API Key Quick Reference

**NVIDIA NIM API:**
- Get key: https://build.nvidia.com/
- Add to: `backend/.env`
- Format: `NVIDIA_API_KEY=nvapi-xxxxx`

**Google Calendar API:**
- Create project: https://console.cloud.google.com/
- Enable API: Google Calendar API
- Create credentials: OAuth 2.0 Desktop App
- Download as: `backend/credentials.json`

---

## 📝 Notes

- This is a hackathon demo - some features are simulated
- Scholarship data is hardcoded (8 real examples)
- Web scraping is mentioned as "future vision"
- Weekly refresh is pitched but not implemented
- Focus is on the intelligence layer (Nemotron reasoning)

---

## 🆘 Need Help?

If you run into issues:
1. Check the Troubleshooting section above
2. Look at terminal logs for error messages
3. Verify all files are in correct locations
4. Make sure all API keys are properly set

---

**Built for NVIDIA Hackathon - Agents for Impact Track** 🚀

Good luck with your demo!


# ScholarBuddy Pro - Quick Start (5 Minutes)

Get up and running in 5 minutes for the hackathon demo.

---

## ⚡ Prerequisites

- Python 3.8+
- Node.js 16+
- NVIDIA API key from https://build.nvidia.com/
- Google credentials.json (see SETUP.md for detailed instructions)

---

## 🚀 Quick Setup

### 1. Backend (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your NVIDIA API key
echo "NVIDIA_API_KEY=nvapi-your-key-here" > .env

# Place credentials.json in this folder (download from Google Cloud Console)

# Start backend
python main.py
```

Backend should be running at http://localhost:8000

---

### 2. Frontend (2 minutes)

**Open a new terminal:**

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start frontend
npm start
```

Frontend should open automatically at http://localhost:3000

---

## 🎯 First Run

1. Fill out the profile form
2. Click "Generate My Scholarship Plan"
3. Wait 5-10 seconds for Nemotron to analyze
4. See color-coded results (Green = Must apply, Yellow = Competitive, Gray = Low priority)
5. Click "Add All to Google Calendar"
6. Authorize with Google (first time only)
7. Check your Google Calendar - deadlines are there!

---

## 🎤 30-Second Pitch

"We built ScholarBuddy Pro, an AI scholarship ops agent for HBCU students. You tell it who you are, and NVIDIA Nemotron scans scholarships, filters for eligibility, ranks by fit and effort, and color-codes them in your calendar. Green means 'you're exactly who they want,' yellow means 'competitive,' gray means 'lottery.' In two minutes, instead of a stressful spreadsheet, you have your semester's scholarship plan in your calendar. Money shouldn't be gatekept by who has time to track deadlines."

---

## 📝 API Keys Needed

1. **NVIDIA NIM API Key:**
   - Get at: https://build.nvidia.com/
   - Put in: `backend/.env`

2. **Google Calendar Credentials:**
   - Create at: https://console.cloud.google.com/
   - Download as: `backend/credentials.json`
   - See SETUP.md for detailed instructions

---

## ✅ You're Ready!

- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- Health check: http://localhost:8000/api/health

Now demo to the judges! 🎓


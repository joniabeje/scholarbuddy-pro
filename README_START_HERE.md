# 🎓 ScholarBuddy Pro - START HERE

**Your AI Scholarship Operations Agent**

Powered by NVIDIA Nemotron | Built for Agents for Impact Track

---

## 🚀 Quick Start (Choose One)

### Option 1: Super Quick (5 minutes)
→ Read **`QUICK_START.md`**

### Option 2: Full Setup (20 minutes)
→ Read **`SETUP.md`**

### Option 3: Just Run It
```bash
chmod +x RUN.sh
./RUN.sh
```
(Requires API keys already set up)

---

## 📚 Documentation Guide

| File | What It's For | Read If... |
|------|---------------|------------|
| **QUICK_START.md** | 5-minute setup | You want to start ASAP |
| **SETUP.md** | Complete setup guide | You want detailed instructions |
| **API_KEYS_GUIDE.md** | Getting API keys | You need NVIDIA or Google keys |
| **PROJECT_OVERVIEW.md** | Understanding the project | You want the full vision & pitch |
| **readme.md** | Original concept notes | You want background context |

---

## 🔑 What You Need

Before you start, get these two things:

### 1. NVIDIA NIM API Key
- Get it: https://build.nvidia.com/
- Put it in: `backend/.env`
- Help: See `API_KEYS_GUIDE.md`

### 2. Google Calendar Credentials
- Get it: https://console.cloud.google.com/
- Download as: `backend/credentials.json`
- Help: See `API_KEYS_GUIDE.md`

---

## 🏗️ Project Structure

```
📁 nvidia hackathon/
│
├── 📂 backend/              ← Python FastAPI server
│   ├── main.py              (Core API + Nemotron)
│   ├── google_calendar.py   (Calendar integration)
│   ├── requirements.txt     (Dependencies)
│   ├── .env                 (YOU CREATE: Add NVIDIA key)
│   └── credentials.json     (YOU DOWNLOAD: Google OAuth)
│
├── 📂 frontend/             ← React web app
│   ├── src/App.js           (Main UI)
│   ├── src/App.css          (Styling)
│   └── package.json         (Dependencies)
│
└── 📄 Documentation
    ├── README_START_HERE.md  (This file)
    ├── QUICK_START.md        (Fast setup)
    ├── SETUP.md              (Detailed setup)
    ├── API_KEYS_GUIDE.md     (Get your keys)
    ├── PROJECT_OVERVIEW.md   (Full vision & demo script)
    └── readme.md             (Original notes)
```

---

## ⚡ Installation Steps

### 1. Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create `backend/.env`:
```
NVIDIA_API_KEY=nvapi-your-key-here
```

Add `backend/credentials.json` (download from Google Cloud)

Start backend:
```bash
python main.py
```

### 2. Frontend Setup

Open new terminal:
```bash
cd frontend
npm install
npm start
```

### 3. Test It

- Backend: http://localhost:8000/api/health
- Frontend: http://localhost:3000

---

## 🎯 How It Works

### User Flow

1. **Input Your Profile** (2 minutes)
   - School, major, GPA, ethnicity, year, interests

2. **Nemotron Analyzes** (5-10 seconds)
   - Matches scholarships to your profile
   - Reasons about fit and effort
   - Assigns priority colors

3. **See Results** (Color-coded)
   - 🟢 **Green:** Must apply (you're ideal candidate)
   - 🟡 **Yellow:** Competitive (apply but don't overinvest)
   - ⚪ **Gray:** Lottery (low priority)

4. **Add to Calendar** (One click)
   - All deadlines → Google Calendar
   - Color-coded by priority
   - Includes detailed notes

---

## 🤖 Why This Is An Agent

**Not just ChatGPT because:**
- ✅ Autonomous matching & filtering
- ✅ Reasoning about eligibility & effort
- ✅ Taking action (writes to calendar)
- ✅ Structured JSON output for automation
- ✅ (Future) Weekly monitoring & updates

**Key phrase:**
> "Our agent doesn't just answer questions. It plans your work."

---

## 🎤 30-Second Pitch

*Use this when demoing:*

> "We built ScholarBuddy Pro, an AI scholarship ops agent for HBCU students. You tell it who you are, and NVIDIA Nemotron scans scholarships, filters for eligibility, ranks by fit and effort, and color-codes them in your calendar. Green means 'you're exactly who they want,' yellow means 'competitive,' gray means 'lottery.'
> 
> In two minutes, instead of a stressful spreadsheet and 20 browser tabs, you have your semester's scholarship plan sitting in your calendar. Money shouldn't be gatekept by who has time to track deadlines. Our agent turns that grind into an automated process."

---

## 📊 Demo Checklist

Before presenting:

**Technical:**
- [ ] Backend running (http://localhost:8000/api/health)
- [ ] Frontend running (http://localhost:3000)
- [ ] NVIDIA API key working
- [ ] Google Calendar authorized
- [ ] Test profile submission works
- [ ] Google Calendar open in browser

**Presentation:**
- [ ] Know your 30-second pitch
- [ ] Can explain why it's an agent (not chatbot)
- [ ] Ready to show calendar integration live
- [ ] Can articulate future vision (weekly refresh)

---

## 🆘 Troubleshooting

### Backend won't start
- Check `.env` file exists with NVIDIA key
- Check `credentials.json` is in backend folder
- Run `pip install -r requirements.txt`

### Frontend won't start
- Run `npm install` in frontend folder
- Check Node.js is installed (`node --version`)

### No scholarships returned
- Check backend terminal for errors
- Verify NVIDIA API key is valid
- Test at https://build.nvidia.com/

### Calendar not working
- Check `credentials.json` is correct
- Delete `token.pickle` and re-authorize
- Make sure you added yourself as test user in Google Cloud Console

**More help:** See `SETUP.md` troubleshooting section

---

## 🎯 What's Next?

After you get it running:

1. **Test with different profiles** - See how Nemotron adapts
2. **Check Google Calendar** - Verify colors and notes
3. **Practice your demo** - Use PROJECT_OVERVIEW.md demo script
4. **Understand the tech** - Read through main.py to explain it
5. **Prepare for Q&A** - Review talking points in PROJECT_OVERVIEW.md

---

## 🏆 Key Messages for Judges

### The Problem
Students miss thousands in scholarships due to tracking overhead

### The Solution
An agent that filters, prioritizes, and automates scholarship management

### Why Nemotron
- Reasoning about eligibility (logic, not just search)
- Effort-vs-reward modeling (judgment)
- Structured output enables automation

### The Impact
HBCU/first-gen students get time back and money found

### What Makes It Agentic
- Autonomous action (calendar writes)
- Recurring value (weekly refresh concept)
- Structured output → downstream automation

---

## 📞 Support

If you're stuck:
1. Check the specific guide for your issue
2. Read terminal error messages carefully
3. Look in `SETUP.md` troubleshooting section
4. Check `API_KEYS_GUIDE.md` for credential issues

---

## 🚀 You've Got This!

The project is **fully functional** and ready to demo.

**Everything is set up for you to:**
- Install dependencies
- Add your API keys
- Run it end-to-end
- Demo to judges

**Read `PROJECT_OVERVIEW.md` for the complete pitch and demo script.**

**Good luck at the hackathon!** 🎓💪

---

**Built with:**
- NVIDIA Nemotron (via NIM API)
- FastAPI (Python)
- React
- Google Calendar API

**Track:** Agents for Impact

**Mission:** Make scholarship money accessible to students who need it most.


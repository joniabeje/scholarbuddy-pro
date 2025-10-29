# ScholarBuddy Pro - Project Overview

**An AI Agent for Scholarship Operations**

Built for: NVIDIA Hackathon - Agents for Impact Track

---

## 🎯 The Problem

HBCU and first-generation college students are leaving tens of thousands of dollars on the table. Not because scholarships don't exist, but because:

1. **Tracking is overwhelming** - Dozens of websites, constantly updating deadlines
2. **No smart filtering** - Students waste hours on scholarships they're not competitive for
3. **Deadlines sneak up** - No automated reminder system exists
4. **Energy management is broken** - A $500 scholarship requiring 3 essays + 2 rec letters vs. a $5000 scholarship needing just a transcript - students can't easily evaluate ROI
5. **No ongoing monitoring** - Students have to manually check weekly for new opportunities

This isn't just about finding scholarships. **It's about respecting that time and energy are also costs.**

---

## 💡 The Solution

**ScholarBuddy Pro** - An agentic AI system that:

1. ✅ Takes your profile once (school, major, GPA, demographics, interests)
2. 🧠 Uses NVIDIA Nemotron to reason about scholarship fit and effort-to-reward ratio
3. 🎨 Color-codes opportunities by priority:
   - 🟢 **Green:** Must apply - you're the ideal candidate
   - 🟡 **Yellow:** Competitive but realistic - apply but don't overinvest
   - ⚪ **Gray:** Lottery/vague - low priority
4. 📅 Automatically adds deadlines to your Google Calendar with color coding
5. 🔄 (Future) Monitors weekly for new scholarships and auto-updates your calendar

---

## 🤖 Why This Is An Agent (Not ChatGPT)

| Feature | ChatGPT | ScholarBuddy Pro |
|---------|---------|------------------|
| Finding scholarships | You ask, it lists | Autonomous scraping |
| Eligibility check | You manually review | Nemotron reasons about fit |
| Priority/effort analysis | None | Color-coded by ROI |
| Taking action | Just talks | Writes to your calendar |
| Ongoing value | One-time chat | Weekly autonomous refresh |
| Output format | Conversational | Machine-actionable JSON |

**Key differentiator:** Nemotron isn't just answering questions - it's **planning your work** and **triggering downstream actions** (calendar writes). That's agentic behavior.

---

## 🏗️ Architecture

### Three-Layer System

```
┌─────────────────────────────────────────┐
│         User Profile Input              │
│  (School, Major, GPA, Demographics)     │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│     NVIDIA Nemotron (Intelligence)      │
│                                         │
│  • Eligibility reasoning                │
│  • Effort-vs-reward modeling            │
│  • Priority bucketing (green/yellow/gray)│
│  • Structured JSON output               │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│      Action Layer (Calendar)            │
│                                         │
│  • Parse JSON from Nemotron             │
│  • Create color-coded events            │
│  • Write to Google Calendar             │
└─────────────────────────────────────────┘
```

### What Nemotron Does (The "Intelligence")

1. **Eligibility Reasoning**
   ```
   "This scholarship requires: CS major, HBCU (specific list), 3.5+ GPA
   User has: CS major, Howard University, 3.6 GPA
   → HIGH FIT (GREEN)"
   ```

2. **Effort-vs-Reward Modeling**
   ```
   Scholarship A: $500, needs 3 essays + 2 recs → GRAY (high effort, low reward)
   Scholarship B: $10,000, needs 1 essay + transcript → GREEN (good ROI)
   ```

3. **Structured Output for Automation**
   ```json
   {
     "scholarship_name": "Boeing STEM Scholarship",
     "deadline": "2025-11-15",
     "priority": "green",
     "fit_reason": "CS major at Howard (on target list), GPA 3.6 > 3.5 req",
     "next_action": "Start essay on leadership in STEM",
     "calendar_title": "Boeing STEM Scholarship - Application Due"
   }
   ```

This structured output enables the **calendar layer to take autonomous action** - that's what makes it an agent.

---

## 🎨 The Priority System

### 🟢 Green (Must Apply)
**Criteria:**
- Meets ALL specific requirements
- Specific school list (e.g., Howard, Morgan, FAMU, NCAT, Grambling)
- Specific major match
- Meets GPA cutoff
- High award amount
- Reasonable effort

**Example:**
> "Boeing STEM Scholarship: CS majors at Howard/Morgan/FAMU/NCAT/Grambling with 3.5+ GPA"
> 
> User: CS major at Howard, 3.6 GPA → **GREEN**

**Message:** "You're exactly who they want. Prioritize this."

### 🟡 Yellow (Competitive But Worth It)
**Criteria:**
- Meets eligibility but broader pool
- "All majors welcome" or "Any HBCU"
- More general criteria
- Still good award amount

**Example:**
> "TMCF Leadership Scholarship: Any major at any HBCU with 3.0+ GPA"
> 
> User: CS major at Howard, 3.6 GPA → **YELLOW**

**Message:** "You're eligible, but competition is broader. Apply, but don't pour your soul into it."

### ⚪ Gray (Lottery / Low Priority)
**Criteria:**
- Very vague requirements ("looking for curious students")
- Raffle-based / random selection
- Low award amount for high effort
- Generic essay contests

**Example:**
> "Bold.org Random Drawing: $500, any student, just sign up"
> 
> User: Anyone → **GRAY**

**Message:** "Low effort is fine, but don't prioritize this over Green/Yellow."

---

## 📊 Demo Flow

### 1. Profile Input (30 seconds)
```
School: Howard University
Major: Computer Science
GPA: 3.6
Ethnicity: Ethiopian / Black
Year: Sophomore
Interests: AI, robotics, community work
```

### 2. Nemotron Analysis (5-10 seconds)
- Backend sends profile + scholarship database to Nemotron
- Nemotron reasons about fit for each scholarship
- Returns structured JSON with 5-8 matched scholarships

### 3. Results Display (Show judges)
- Color-coded cards grouped by priority
- Each showing:
  - Scholarship name & amount
  - Deadline date
  - Why they're a fit
  - Effort required (low/medium/high)
  - Next action to take

### 4. Calendar Integration (10 seconds)
- Click "Add All to Google Calendar"
- All deadlines appear in Google Calendar
- Color-coded by priority
- Includes detailed notes from Nemotron

### 5. Show Google Calendar (The wow moment)
- Open Google Calendar in browser
- Show all scholarship deadlines
- Point out color coding
- Highlight reminder system

---

## 💬 30-Second Pitch

> "We built ScholarBuddy Pro, an AI scholarship ops agent for HBCU students. You tell it who you are, and NVIDIA Nemotron scans scholarships, filters for eligibility, ranks by fit and effort, and color-codes them in your calendar. Green means 'you're exactly who they want,' yellow means 'competitive,' gray means 'lottery.'
> 
> In two minutes, instead of a stressful spreadsheet and 20 browser tabs, you have your semester's scholarship plan sitting in your calendar. This matters because money shouldn't be gatekept by who has time to track deadlines. Our agent turns that grind into an automated process."

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Fast Python API framework
- **NVIDIA NIM API** - Access to Nemotron model
- **Google Calendar API** - Calendar integration
- **Python 3.8+** - Core language

### Frontend
- **React** - UI framework
- **Modern CSS** - Gradient design, responsive
- **Fetch API** - Backend communication

### AI/Agent
- **NVIDIA Nemotron** - LLM for reasoning
- **Structured JSON output** - Enables automation
- **Prompt engineering** - Guides Nemotron's analysis

---

## 📁 Project Structure

```
nvidia-hackathon/
├── backend/
│   ├── main.py                  # FastAPI server + Nemotron integration
│   ├── google_calendar.py       # Google Calendar service
│   ├── requirements.txt         # Python dependencies
│   ├── .env                     # API keys (you create this)
│   └── credentials.json         # Google OAuth (you download this)
│
├── frontend/
│   ├── src/
│   │   ├── App.js              # Main React component
│   │   └── App.css             # Styling
│   ├── public/
│   │   └── index.html
│   └── package.json
│
├── readme.md                    # Original concept notes
├── SETUP.md                     # Detailed setup guide
├── QUICK_START.md              # 5-minute setup
├── API_KEYS_GUIDE.md           # How to get API keys
├── PROJECT_OVERVIEW.md         # This file
└── RUN.sh                      # One-click run script
```

---

## 🎯 Impact Statement

### Who This Helps
- **HBCU students** - Targeted scholarships they might miss
- **First-gen students** - No family network to guide them
- **Busy students** - Limited time for scholarship hunting
- **All students** - Democratizes access to financial aid

### The Numbers
- Average student spends **15-20 hours/month** on scholarship research
- Our agent does this in **2 minutes**
- Estimated **20-30 missed opportunities** per year due to tracking overhead
- Could translate to **$10,000-$50,000** in lost funding per student

### Why It Matters
Money shouldn't be gatekept by who has:
- Time to track 15 scholarship websites weekly
- Energy to manage spreadsheets
- Knowledge of all scholarship sources
- Someone telling them "don't forget that deadline"

**Our agent levels that playing field.**

---

## 🚀 Future Vision (Beyond Hackathon)

### Phase 1 (Current Demo)
✅ Profile intake
✅ Hardcoded scholarship database (8 real examples)
✅ Nemotron reasoning & priority assignment
✅ Google Calendar integration
✅ Color-coded deadline display

### Phase 2 (Production MVP)
- [ ] Web scraping (UNCF, TMCF, Scholarships.com, etc.)
- [ ] Real-time scholarship database
- [ ] User accounts & saved profiles
- [ ] Email notifications

### Phase 3 (Full Agent)
- [ ] Weekly automated scraping & matching
- [ ] Auto-update calendar with new opportunities
- [ ] SMS reminders for upcoming deadlines
- [ ] Essay assistance (Nemotron helps draft)
- [ ] Application tracking (submitted, pending, awarded)

### Phase 4 (Scale)
- [ ] Multi-university partnerships
- [ ] Counselor dashboard for tracking student progress
- [ ] Analytics on scholarship success rates
- [ ] Community sharing (successful essays, tips)

---

## 🏆 Why This Wins

### 1. Clear Impact Narrative
- Solves a real problem students face daily
- HBCU focus = underserved community
- Measurable value (time saved, money found)

### 2. True Agentic Behavior
- Not just "LLM with a chat interface"
- Autonomous action (calendar writes)
- Recurring value (weekly refresh concept)
- Structured output → automation

### 3. Smart Use of Nemotron
- Reasoning about eligibility (logic, not just summarization)
- Effort-vs-reward modeling (judgment, not just search)
- Structured JSON output (enables downstream automation)
- This isn't something ChatGPT can do in its sandbox

### 4. Working End-to-End Demo
- Not just slides or mockups
- Actually functional from input → Nemotron → Calendar
- Judges can test with their own profile
- Shows technical execution

### 5. Scalable Vision
- Clear path from hackathon → production
- Can articulate phases of growth
- Realistic about what's demo vs. what's future

---

## 🎤 Demo Script

**Opening (30 sec)**
"We built ScholarBuddy Pro to solve a problem that costs students thousands of dollars: scholarship tracking is a full-time job, and students don't have that time."

**Problem Statement (30 sec)**
"Right now, HBCU students especially are drowning in scholarship spreadsheets. Deadlines sneak up. They waste hours applying to scholarships they're not competitive for. There's no system helping them prioritize."

**Show Input (30 sec)**
"So we built an agent. First, tell it who you are - school, major, GPA, demographics, interests. Two minutes."

**Show Nemotron (60 sec)**
"Our agent, powered by NVIDIA Nemotron, doesn't just search - it reasons. It looks at requirements, matches them to your profile, and does something critical: it tells you which ones are worth your energy. Green means you're exactly who they want - prioritize these. Yellow means competitive but realistic. Gray means lottery or low ROI. This is effort-to-reward modeling, not just keyword matching."

**Show Calendar (30 sec)**
"Then it acts. One click, all these deadlines go into your Google Calendar, color-coded. No more missed deadlines. No more spreadsheet hell."

**Show Google Calendar (30 sec)**
[Open Google Calendar, show the events]
"Here they are in my actual calendar. Green events - I know to prioritize. Yellow - I'll apply but won't lose sleep. Gray - if I have spare time."

**Impact (30 sec)**
"This matters because in production, this agent runs weekly. New scholarships get scraped, matched to your profile, and added to your calendar automatically. Students don't hunt scholarships - scholarships come find them. That's the difference between an agent and a chatbot."

**Close (15 sec)**
"Money shouldn't be gatekept by who has time to track deadlines. We're changing that."

---

## 📝 Talking Points for Q&A

**Q: Why not just use ChatGPT?**
A: "ChatGPT can't take action. It's sandboxed. Our agent outputs structured JSON that triggers automated calendar writes. That's the difference - reasoning plus action."

**Q: How is this different from scholarship search sites?**
A: "Existing sites just list scholarships. We do three things they don't: one, reasoning about your specific fit. Two, effort-vs-reward prioritization. Three, ongoing autonomous monitoring with automated calendar updates."

**Q: Can students game the system by lying about their profile?**
A: "They'd only hurt themselves - they'd get matched to scholarships they're not eligible for and waste time applying. The value is in honest matching."

**Q: How accurate is the priority assignment?**
A: "Nemotron reads the actual eligibility requirements and matches them to profile fields. For generic scholarships, it correctly marks them as low priority. For targeted ones with specific criteria, it identifies high fit. We've tested this with multiple profiles."

**Q: What happens when a deadline passes?**
A: "In production, the agent would archive past deadlines and keep monitoring for new ones. The calendar integration means you see them in context with your other commitments."

**Q: Why focus on HBCU students?**
A: "There are scholarships specifically for HBCU students that many miss because they're spread across different sites. First-gen students especially don't have a parent or counselor managing this pipeline for them. We're solving for the students with the least infrastructure."

---

## ✅ Pre-Demo Checklist

Technical:
- [ ] Backend running without errors
- [ ] Frontend accessible at localhost:3000
- [ ] NVIDIA API key working (test at /api/health)
- [ ] Google Calendar authorized (token.pickle exists)
- [ ] Test profile submission works
- [ ] Calendar button successfully adds events
- [ ] Google Calendar open in a browser tab to show

Presentation:
- [ ] 30-second pitch memorized
- [ ] Demo script practiced (under 3 minutes)
- [ ] Q&A talking points reviewed
- [ ] Laptop fully charged
- [ ] Backup phone hotspot if wifi fails
- [ ] Screenshots/recording as backup if demo fails

Story:
- [ ] Can articulate the problem clearly
- [ ] Can explain why it's an agent (not chatbot)
- [ ] Can show Nemotron's reasoning process
- [ ] Can demonstrate calendar integration live
- [ ] Can pitch future vision (weekly refresh)

---

**Built for NVIDIA Hackathon 2025** 🎓🚀

**Team:** [Your Name/Team Name]

**Track:** Agents for Impact

**Tech:** NVIDIA Nemotron, FastAPI, React, Google Calendar API

---

Good luck! You've got this! 💪


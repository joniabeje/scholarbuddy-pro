# 🎓 ScholarBuddy Pro

> AI-powered scholarship agent that matches students with opportunities and automatically adds deadlines to Google Calendar

Built with **NVIDIA Nemotron** for the NVIDIA AI Agents Hackathon

[![NVIDIA](https://img.shields.io/badge/NVIDIA-Nemotron-76b900?logo=nvidia)](https://build.nvidia.com)
[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://python.org)
[![React](https://img.shields.io/badge/React-18-61dafb?logo=react)](https://react.dev)

## 🎯 The Problem

Students miss **thousands of dollars** in scholarships because:
- Deadlines are scattered across dozens of websites
- Most scholarships don't match their profile
- No way to prioritize high-fit vs. low-ROI opportunities
- Tracking everything manually is overwhelming

**Especially for first-gen and HBCU students who don't have someone managing the pipeline for them.**

## 🤖 The Solution

ScholarBuddy Pro is an **agentic AI system** that:
- ✅ Analyzes your profile (school, major, GPA, background)
- ✅ Matches you with eligible scholarships using **NVIDIA Nemotron**
- ✅ Prioritizes by fit (green/yellow/gray color coding)
- ✅ Estimates time investment for each application
- ✅ Generates essay talking points
- ✅ **Automatically adds deadlines to Google Calendar**

**In 2 minutes, you have a semester's scholarship plan sitting in your calendar, prioritized by actual fit.**

## 🏗️ Tech Stack

- **AI Engine:** NVIDIA Nemotron Super 49B via NIM API
- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Automation:** Google Calendar API + OAuth 2.0

## 🚀 Features

### 1. **Multi-Agent Reasoning**
- **Matcher Agent:** Analyzes eligibility criteria step-by-step
- **Coach Agent:** Generates application strategy and essay talking points

### 2. **Visible AI Thinking**
- See Nemotron's reasoning in real-time
- "CS major ✅, Howard HBCU ✅, GPA 3.96 > 3.5 ✅"
- Demonstrates true agentic behavior

### 3. **Smart Prioritization**
- **GREEN:** Perfect fit (you're the ideal candidate)
- **YELLOW:** Competitive but realistic
- **GRAY:** Lottery/random (don't waste hours on essays)

### 4. **Time Investment Estimates**
- "2-3 hours: 1 hour essay draft, 30 min revision, 30 min forms/docs"
- Helps students invest energy wisely

### 5. **Automatic Calendar Integration**
- One-click adds all deadlines to Google Calendar
- Color-coded by priority
- Includes application details and next steps

### 6. **Essay Strategy**
- AI-generated talking points based on your profile
- "1. How my SWE experience shapes my problem-solving approach"
- "2. Addressing bias in machine learning models"
- "3. Career goals in AI research and mentorship"

### 7. **Document Checklist**
- Auto-generated list of required documents
- Transcript, resume, recommendation letters, essays

## 🎬 How It Works

```
1. User enters profile
   └─> School, major, GPA, interests

2. Nemotron analyzes 8 scholarships
   └─> Checks eligibility criteria
   └─> "CS major ✅, Howard HBCU ✅, GPA 3.96 > 3.5 ✅"

3. Agent reasons & prioritizes
   └─> GREEN (perfect fit), YELLOW (competitive), GRAY (lottery)

4. Generates strategy
   └─> Essay talking points, time estimates, document checklist

5. Takes action
   └─> Adds all deadlines to Google Calendar automatically
```

## 📦 Quick Start

### Prerequisites
- Python 3.12+
- Node.js 16+
- NVIDIA API key ([Get one here](https://build.nvidia.com))
- Google Cloud project with Calendar API enabled

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your NVIDIA API key
echo "NVIDIA_API_KEY=your_key_here" > .env

# Set up Google Calendar (see SETUP.md for details)
# Download credentials.json from Google Cloud Console

# Start backend
python main.py
```

Backend runs at `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start frontend
npm start
```

Frontend runs at `http://localhost:3000`

### Detailed Setup Guide

See [SETUP.md](SETUP.md) for complete instructions including:
- Getting NVIDIA API key
- Setting up Google Calendar OAuth
- Troubleshooting common issues

## 🏆 Why This Wins the Nemotron Prize Track

From the NVIDIA Nemotron Prize Track criteria:

| Criteria | How We Meet It |
|----------|----------------|
| **Autonomous reasoning** | Nemotron analyzes eligibility with multi-step logic |
| **Multi-step workflows** | Profile → Match → Reason → Generate → Calendar |
| **Tool integration** | Google Calendar API automation (real-world action) |
| **Real-world applicability** | Solves actual problem affecting millions of students |
| **Nemotron-specific strengths** | Structured JSON output, advanced reasoning, function calling |
| **Visible decision-making** | Agent Reasoning panel shows thinking process |
| **Multi-agent orchestration** | Matcher Agent + Coach Agent working together |

## 💡 Key Differentiators from "Just ChatGPT"

1. **Takes Action:** Doesn't just talk—actually adds events to your calendar
2. **Structured Output:** Returns machine-usable JSON, not just text
3. **Multi-Agent System:** Specialized agents for matching vs. coaching
4. **Autonomous Workflow:** Can run weekly to find new scholarships (future)
5. **Respects Time:** Prioritizes by effort vs. reward, not just eligibility

## 📈 Future Roadmap

### Phase 1 (Next 1-2 weeks)
- [ ] User accounts & authentication
- [ ] Application progress tracker
- [ ] Real web scraping (UNCF, TMCF, Scholarships.com)

### Phase 2 (1-3 months)
- [ ] AI essay draft generation
- [ ] Smart document management
- [ ] Recommendation letter tracker
- [ ] Email reminders for deadlines

### Phase 3 (3-6 months)
- [ ] Mobile app with push notifications
- [ ] Community features (success stories)
- [ ] True multi-agent orchestration with LangGraph
- [ ] Financial aid impact predictor

## 🎤 Demo Script (For Judges)

**30-second pitch:**

> "We built ScholarBuddy Pro, an AI scholarship ops agent for HBCU students. You tell it who you are—your school, GPA, major, background. Our agent, powered by NVIDIA Nemotron, scans scholarship info and returns only the ones you're actually eligible for. But it doesn't stop there. Nemotron ranks each one by fit and effort, puts a deadline on your calendar, and color codes it: green means 'you're exactly who they want,' yellow means 'possible but competitive,' gray means 'lottery, don't waste three hours writing essays.' So in two minutes, instead of a stressful spreadsheet and 20 tabs, you literally walk away with your semester's scholarship plan already sitting in your calendar. This matters because money shouldn't be gatekept by who has time to track deadlines. Our agent turns that grind into an automated process."

## 🛠️ Project Structure

```
scholarbuddy-pro/
├── backend/
│   ├── main.py              # FastAPI app + Nemotron integration
│   ├── google_calendar.py   # Calendar API logic
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # API keys (not in repo)
├── frontend/
│   ├── src/
│   │   ├── App.js          # React main component
│   │   └── App.css         # NVIDIA green theme
│   └── package.json        # Node dependencies
├── SETUP.md                # Detailed setup guide
└── README.md               # This file
```

## 🤝 Contributing

This project was built for the NVIDIA AI Agents Hackathon. Contributions are welcome!

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Built with [NVIDIA NIM](https://build.nvidia.com) and Nemotron Super 49B
- Inspired by the real challenges HBCU students face in accessing scholarships
- Thanks to the NVIDIA AI Agents Hackathon for the opportunity

## 📧 Contact

**Joni Abeje** - [@joniabeje](https://github.com/joniabeje)

---

**Made with 💚 for HBCU students**

*"Money shouldn't be gatekept by who has time to track deadlines."*

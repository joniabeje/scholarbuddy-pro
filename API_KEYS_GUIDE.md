# 🔑 API Keys Setup Guide

Step-by-step instructions with screenshots descriptions for getting your API keys.

---

## Part 1: NVIDIA NIM API Key (5 minutes)

### What You Need
- An email address
- Internet connection

### Steps

#### 1. Visit NVIDIA Build
Go to: **https://build.nvidia.com/**

#### 2. Sign Up / Log In
- Click **"Sign In"** in the top right
- If you don't have an account:
  - Click **"Create Account"**
  - Use your email (can use personal Gmail)
  - Verify your email
  - Complete profile

#### 3. Navigate to API Keys
- Once logged in, look for **"API Keys"** or **"Get API Key"** section
- Usually in the top navigation or user menu

#### 4. Generate API Key
- Click **"Generate API Key"** or **"Create New API Key"**
- Give it a name like "ScholarBuddy Pro"
- Click **Generate**

#### 5. Copy Your Key
- You'll see a key starting with `nvapi-`
- Click the **Copy** button
- **IMPORTANT:** Save this somewhere - you can't see it again!

Example key format:
```
nvapi-1234567890abcdefghijklmnopqrstuvwxyz
```

#### 6. Add to Your Project
1. Open your `backend` folder
2. Create a file named `.env`
3. Add this line (replace with your actual key):
```
NVIDIA_API_KEY=nvapi-1234567890abcdefghijklmnopqrstuvwxyz
```
4. Save the file

#### 7. Test It
- Start your backend: `python backend/main.py`
- Visit: http://localhost:8000/api/health
- Look for: `"nvidia_api_configured": true`

✅ **Done!** Your NVIDIA API key is set up.

---

## Part 2: Google Calendar API (15 minutes)

### What You Need
- A Google account (Gmail)
- Access to Google Cloud Console

### Steps

#### Step 1: Create Google Cloud Project

1. **Go to Google Cloud Console**
   - Visit: https://console.cloud.google.com/
   - Sign in with your Google account

2. **Create New Project**
   - Look for project dropdown at the top (says "Select a project")
   - Click **"NEW PROJECT"**
   - Project name: `ScholarBuddy Pro`
   - Leave organization as default
   - Click **"CREATE"**
   - Wait 10-20 seconds for project creation

3. **Select Your Project**
   - Click the project dropdown again
   - Select "ScholarBuddy Pro"
   - Make sure it's active (shown in top bar)

#### Step 2: Enable Google Calendar API

1. **Open API Library**
   - In the left sidebar, find **"APIs & Services"**
   - Click **"Library"**

2. **Find Calendar API**
   - In the search bar, type: `Google Calendar API`
   - Click on **"Google Calendar API"** in results

3. **Enable It**
   - Click the blue **"ENABLE"** button
   - Wait a few seconds
   - You'll see "API enabled" confirmation

#### Step 3: Configure OAuth Consent Screen

This tells Google what your app is and what it does.

1. **Start OAuth Setup**
   - Go to **"APIs & Services" > "OAuth consent screen"** (left sidebar)

2. **Choose User Type**
   - Select **"External"** (this lets you use any Google account)
   - Click **"CREATE"**

3. **Fill App Information**
   
   **App information section:**
   - App name: `ScholarBuddy Pro`
   - User support email: Your email address
   - App logo: (optional, skip for now)
   
   **App domain section:**
   - You can leave these blank for hackathon
   
   **Authorized domains:**
   - Leave blank for now
   
   **Developer contact:**
   - Add your email address

   Click **"SAVE AND CONTINUE"**

4. **Add Scopes**
   - Click **"ADD OR REMOVE SCOPES"**
   - In the filter box, type: `calendar`
   - Find and check: `https://www.googleapis.com/auth/calendar`
   - It should say "View and edit events on all your calendars"
   - Click **"UPDATE"**
   - Click **"SAVE AND CONTINUE"**

5. **Add Test Users**
   - Click **"+ ADD USERS"**
   - Enter your Gmail address (the one you'll use for testing)
   - Click **"ADD"**
   - Click **"SAVE AND CONTINUE"**

6. **Review and Finish**
   - Review your settings
   - Click **"BACK TO DASHBOARD"**

#### Step 4: Create OAuth Credentials

Now we create the actual credentials file.

1. **Go to Credentials**
   - Click **"APIs & Services" > "Credentials"** (left sidebar)

2. **Create Credentials**
   - Click **"+ CREATE CREDENTIALS"** at the top
   - Select **"OAuth client ID"**

3. **Choose Application Type**
   - Application type: Select **"Desktop app"**
   - Name: `ScholarBuddy Desktop Client`
   - Click **"CREATE"**

4. **Download Credentials**
   - You'll see a popup: "OAuth client created"
   - Click **"DOWNLOAD JSON"** button
   - Save the file

5. **Rename and Move File**
   - Rename the downloaded file to exactly: `credentials.json`
   - Move it to your `backend/` folder
   - It should be at: `backend/credentials.json`

#### Step 5: Verify Setup

Your `backend/` folder should now have:
```
backend/
├── main.py
├── google_calendar.py
├── requirements.txt
├── .env                    ← NVIDIA API key here
└── credentials.json        ← Google OAuth here
```

✅ **Done!** Your Google Calendar API is set up.

---

## Part 3: First Time Authorization

When you first click "Add to Google Calendar" in the app:

### What Will Happen

1. **Browser Opens Automatically**
   - A new browser tab/window opens
   - Shows Google login screen

2. **Sign In**
   - Sign in with the Google account you added as a test user
   - (The same one you're using for Google Calendar)

3. **Warning Screen**
   - You'll see: "Google hasn't verified this app"
   - This is NORMAL and SAFE (you created the app!)
   - Click **"Advanced"**
   - Click **"Go to ScholarBuddy Pro (unsafe)"**

4. **Grant Permission**
   - You'll see: "ScholarBuddy Pro wants to access your Google Account"
   - It lists: "See, edit, share, and permanently delete all calendars you can access"
   - This is correct - we need this to add events
   - Click **"Allow"**

5. **Success**
   - Browser shows: "The authentication flow has completed"
   - You can close this tab
   - Return to your app

6. **Token Saved**
   - A file `token.pickle` is created in `backend/`
   - This saves your authorization
   - Next time you won't need to authorize again

### Troubleshooting Authorization

**Problem: Browser doesn't open**
- Check backend terminal for errors
- Make sure `credentials.json` is in `backend/` folder
- Try restarting the backend

**Problem: "redirect_uri_mismatch" error**
- Your credentials type might be wrong
- Delete `credentials.json`
- Go back to Google Cloud Console
- Make sure you created **"Desktop app"** not "Web application"

**Problem: "Access blocked: ScholarBuddy Pro has not completed verification"**
- Go to OAuth consent screen in Google Cloud Console
- Make sure you added your email as a test user
- Make sure OAuth consent screen status is "Testing" not "In production"

**Problem: Authorization completes but calendar doesn't update**
- Check that `token.pickle` was created in `backend/`
- Check backend terminal for error messages
- Try visiting https://calendar.google.com to see if events appear

---

## 🎯 Quick Reference

### NVIDIA NIM API
- **Where to get:** https://build.nvidia.com/
- **Where to put:** `backend/.env`
- **Format:** `NVIDIA_API_KEY=nvapi-your-key-here`
- **How to test:** http://localhost:8000/api/health

### Google Calendar API
- **Where to get:** https://console.cloud.google.com/
- **Where to put:** `backend/credentials.json`
- **First time:** Browser will open for authorization
- **After first time:** Authorization saved in `token.pickle`

### Files You Need

```
backend/
├── .env                     ← Create this, add NVIDIA key
├── credentials.json         ← Download from Google Cloud
└── token.pickle            ← Auto-generated on first auth
```

---

## ✅ Verification Checklist

Before demoing:

- [ ] `backend/.env` exists with valid NVIDIA API key
- [ ] `backend/credentials.json` exists
- [ ] Backend starts without errors
- [ ] http://localhost:8000/api/health shows `nvidia_api_configured: true`
- [ ] Frontend loads at http://localhost:3000
- [ ] Can submit profile and get scholarship results
- [ ] Can click "Add to Calendar" successfully
- [ ] `backend/token.pickle` created after first auth
- [ ] Scholarships appear in Google Calendar with colors

---

## 🆘 Common Issues

### Issue: "NVIDIA_API_KEY not set"
**Fix:**
1. Check `.env` file exists in `backend/`
2. Check it contains: `NVIDIA_API_KEY=nvapi-...`
3. No spaces around the `=`
4. Restart backend server

### Issue: "credentials.json not found"
**Fix:**
1. Download OAuth credentials from Google Cloud Console
2. Save as exactly `credentials.json`
3. Move to `backend/` folder (not `backend/google_calendar.py`)
4. Restart backend server

### Issue: "Failed to call Nemotron API"
**Fix:**
1. Test your key at https://build.nvidia.com/
2. Make sure it starts with `nvapi-`
3. Check you have internet connection
4. Try generating a new key

### Issue: Calendar authorization keeps failing
**Fix:**
1. Delete `token.pickle` from `backend/`
2. Make sure you're signed in to Google Cloud Console
3. Check you added yourself as test user
4. Make sure OAuth consent screen is in "Testing" mode
5. Try authorization again

---

## 📞 Support

If you're still stuck:
1. Check terminal logs (both backend and frontend)
2. Read error messages carefully
3. Google the specific error
4. Check SETUP.md for more details

---

**You've got this! 🚀**


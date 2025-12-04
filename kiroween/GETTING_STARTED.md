# 🔥 Getting Started with FrankenStory

Welcome to FrankenStory - The Living AI Horror Engine! This guide will get you up and running in minutes.

## 📋 What You Need

Before starting, make sure you have:
- ✅ Python 3.8 or higher
- ✅ Node.js 16 or higher
- ✅ A terminal/command prompt
- ✅ A web browser

## 🚀 Quick Start (3 Steps)

### Step 1: Verify Installation

Run the verification script to check everything is in place:

```bash
python verify_installation.py
```

You should see all files marked with ✓. Don't worry about missing dependencies - we'll install those next!

### Step 2: Install Dependencies

**Backend (Python):**
```bash
cd backend
pip install -r requirements.txt
cd ..
```

**Frontend (Node):**
```bash
cd frontend
npm install
cd ..
```

### Step 3: Start the Game

**Option A: Use Startup Scripts (Easiest)**

Windows:
```bash
start.bat
```

Linux/Mac:
```bash
chmod +x start.sh
./start.sh
```

**Option B: Manual Start**

Terminal 1 (Backend):
```bash
cd backend
python app.py
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

Then open: http://localhost:3000

## 🎮 First Playthrough

1. **Choose a Theme** - Start with "Haunted Manor" for classic horror
2. **Read the Intro** - Set the scene
3. **Take Actions** - Click buttons to explore
4. **Watch Scores** - Fear, sanity, discovery, danger
5. **Trigger a Glitch** - After 4+ actions, watch for corruption!
6. **View Generated Files** - Check the Kiro pane on the right

## 🔍 What to Explore

### The Map
- 7x7 grid showing your exploration
- Current position marked with 👁️
- Visited rooms marked with •

### The Scores
- **Fear** (green → yellow → red) - How scared you are
- **Sanity** (green → yellow → red) - Your mental state
- **Discovery** (higher is better) - Secrets found
- **Danger** (lower is better) - Immediate threats

### The Kiro Pane
- Shows auto-generated Python files
- Click files to view code
- Files are REAL - check `backend/kiro_generated/`
- Updates automatically every 5 seconds

### The History
- Shows your last 5 actions
- Scroll to see what happened
- Track your journey

## 🎭 Try All Themes

1. **Haunted Manor** - Victorian ghost story
2. **Abandoned Ship** - Maritime horror
3. **Abandoned Carnival** - Surreal nightmare
4. **Cyber Crypt** - Digital horror

Each theme has 20+ unique scenes!

## 🔥 Trigger Your First Glitch

Glitch events are the heart of FrankenStory:

1. Take at least 4 actions
2. Keep taking actions (40% chance each time)
3. When it triggers, you'll see:
   - Screen glitch effect
   - Red warning message
   - New file in Kiro pane
4. Click the file to see the generated code
5. Check `backend/kiro_generated/` folder

## 📚 Next Steps

Once you're comfortable:

1. **Read the Full Docs**
   - `README.md` - Complete documentation
   - `architecture_diagram.md` - How it works
   - `FUTURE_WORK.md` - What's possible

2. **Extend the Game**
   - `kiro_prompts_pro.md` - Add features with Kiro
   - Create new themes
   - Add new glitch types

3. **Share Your Experience**
   - Take screenshots
   - Share generated files
   - Contribute improvements

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version

# Should be 3.8+
# If not, install Python 3.8 or higher

# Reinstall dependencies
cd backend
pip install --upgrade -r requirements.txt
```

### Frontend won't start
```bash
# Check Node version
node --version

# Should be 16+
# If not, install Node 16 or higher

# Clear and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Can't connect to backend
- Make sure backend is running (Terminal 1)
- Check for errors in backend terminal
- Verify port 5000 is not in use
- Try restarting both servers

### No glitch events
- Take more actions (need at least 4)
- It's a 40% chance - keep trying!
- Check browser console (F12) for errors
- Verify `backend/kiro_generated/` folder exists

### Browser shows blank page
- Check frontend terminal for errors
- Try clearing browser cache
- Try a different browser
- Check that both servers are running

## 💡 Pro Tips

1. **Low Sanity = Weird Descriptions**
   - Let your sanity drop below 50
   - Watch the descriptions change

2. **High Fear = Intense Scenes**
   - Build up fear to 70+
   - Experience escalating horror

3. **Explore the Map**
   - Try to visit all 49 rooms
   - Different actions move you differently

4. **Read Generated Code**
   - The files are educational
   - See how corruption increases
   - Learn Python patterns

5. **Try Different Action Sequences**
   - Each action type generates different scenes
   - Experiment with combinations

## 🎯 Goals to Try

- [ ] Trigger your first glitch
- [ ] Generate 5 different files
- [ ] Try all 4 themes
- [ ] Visit 25+ rooms on the map
- [ ] Get fear above 75
- [ ] Get sanity below 25
- [ ] Find a puzzle (in themes, not yet in UI)
- [ ] Read all generated code
- [ ] Survive 20+ actions
- [ ] Experience all glitch types

## 📖 Documentation Guide

**Start Here:**
- `GETTING_STARTED.md` (this file) - First steps
- `QUICKSTART.md` - 5-minute setup
- `README.md` - Complete guide

**Understanding the System:**
- `architecture_diagram.md` - How it works
- `PROJECT_SUMMARY.md` - What was built
- `FILE_MANIFEST.md` - All files explained

**For Developers:**
- `kiro_prompts_pro.md` - Extend with Kiro
- `FUTURE_WORK.md` - Enhancement ideas
- Backend code - Well commented

**For Presentations:**
- `demo_script_pro.md` - 3-minute demo
- `devpost_submission_pro.md` - Hackathon submission

## 🎬 Watch It Work

The magic happens in real-time:

1. **You take an action** → Frontend sends to backend
2. **Backend generates scene** → Selects from theme
3. **Backend updates state** → Scores, map, history
4. **Backend checks for glitch** → 40% chance after 4 actions
5. **Glitch triggers** → Creates Python file
6. **Frontend updates** → Shows everything
7. **You see the file** → In Kiro pane
8. **File exists on disk** → Check the folder!

## 🌟 What Makes This Special

- **No External APIs** - Completely local
- **Real File Generation** - Actual Python modules
- **4 Complete Themes** - 80+ unique scenes
- **Autonomous Creation** - Kiro generates code
- **Professional Quality** - Production-ready
- **Fully Documented** - Everything explained
- **Open Source** - MIT License

## 🎉 You're Ready!

You now know everything you need to experience FrankenStory.

**Choose your nightmare. Take your first action. Watch reality fracture.**

The code writes itself. Literally. 🔥

---

**Questions? Check the other docs. Issues? See troubleshooting. Ready? Start the game!**

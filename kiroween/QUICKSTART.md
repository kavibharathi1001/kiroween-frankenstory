# FrankenStory - Quick Start Guide

Get FrankenStory running in under 5 minutes!

## ⚡ Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

## 🚀 Installation

### 1. Backend Setup (Terminal 1)

```bash
# Navigate to backend
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Start the Flask server
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### 2. Frontend Setup (Terminal 2)

```bash
# Navigate to frontend
cd frontend

# Install Node dependencies
npm install

# Start the development server
npm run dev
```

You should see:
```
Local: http://localhost:3000
```

## 🎮 Play the Game

1. Open your browser to `http://localhost:3000`
2. Choose a horror theme
3. Click "BEGIN"
4. Take actions and watch the horror unfold!

## 🔥 Trigger a Glitch Event

1. Perform at least 4 actions (look, run, hide, inspect, open)
2. There's a 40% chance of a glitch event after each action
3. When it triggers, check the "KIRO GENERATED FILES" panel
4. Click on the generated file to view the corrupted code
5. Check `backend/kiro_generated/` folder to see the actual file!

## 🗺️ Features to Try

- **Map Panel** - Watch your exploration path
- **Score Panel** - See fear, sanity, discovery, and danger change
- **History** - Review your last 5 actions
- **Kiro Files** - View auto-generated Python modules
- **Multiple Themes** - Try all 4 horror scenarios

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Frontend won't start
```bash
# Check Node version
node --version  # Should be 16+

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

### Port already in use
```bash
# Backend (change port in app.py)
# Change: app.run(debug=True, port=5000)
# To: app.run(debug=True, port=5001)

# Frontend (change port in vite.config.js)
# Change: port: 3000
# To: port: 3001
```

### No glitch events triggering
- Perform more actions (need at least 4)
- It's a 40% chance, so keep trying
- Check browser console for errors
- Verify `backend/kiro_generated/` folder exists

## 📁 Project Structure

```
FrankenStory/
├── backend/          # Flask API
│   ├── app.py       # Main server
│   ├── themes/      # Horror scenarios
│   └── kiro_generated/  # Auto-generated files
│
└── frontend/        # React UI
    └── src/
        ├── App.jsx  # Main app
        └── components/  # UI components
```

## 🎯 Next Steps

1. ✅ Get the game running
2. ✅ Trigger your first glitch
3. ✅ Try all 4 themes
4. 📖 Read the full README.md
5. 🔧 Check out FUTURE_WORK.md for enhancement ideas
6. 🎨 Explore kiro_prompts_pro.md for advanced features

## 💡 Tips

- **Low sanity?** Descriptions get weirder
- **High fear?** Scenes get more intense
- **Explore the map** - Visit all 49 rooms
- **Check generated files** - They're real Python code!
- **Try different actions** - Each generates unique scenes

## 🆘 Still Having Issues?

1. Check that both backend AND frontend are running
2. Verify no firewall blocking ports 3000 or 5000
3. Try a different browser
4. Check browser console for errors (F12)
5. Review backend terminal for error messages

## 🎉 You're Ready!

The horror awaits. Choose your nightmare and begin...

---

**⚠️ Remember: This game generates real files in your system. They're safe Python modules, but review before executing any generated code. ⚠️**

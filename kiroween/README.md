# 🔥 FrankenStory - The Living AI Horror Engine (Kiro Edition)

A dynamic horror storytelling engine that generates procedural horror scenes, corrupts reality through glitch events, and autonomously creates code files in your system. Built for the Kiro AI Coding Agent Hackathon.

## 🎃 What is FrankenStory?

FrankenStory is an interactive horror experience where:
- **AI generates dynamic horror scenes** based on your actions
- **Glitch events corrupt the game** and auto-generate Python modules
- **Your choices matter** - fear, sanity, discovery, and danger scores evolve
- **The game writes itself** - Kiro-generated files appear in your backend
- **Multiple horror themes** - Haunted Manor, Abandoned Ship, Carnival, Cyber Crypt
- **No external APIs** - completely local, template-based generation

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Backend runs on `http://localhost:5000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:3000`

## 🎮 How to Play

1. **Choose Your Nightmare** - Select from 4 horror themes
2. **Take Actions** - Look, run, hide, inspect, open
3. **Survive** - Manage your fear, sanity, and danger levels
4. **Watch Reality Break** - Glitch events trigger after 4+ actions
5. **Explore Kiro Files** - View auto-generated corrupted modules

## 🏗️ Architecture

```
FrankenStory/
├── backend/
│   ├── app.py                 # Flask REST API
│   ├── generator.py           # Story generation engine
│   ├── glitch_engine.py       # Glitch event system
│   ├── themes/                # JSON story templates
│   │   ├── haunted_manor.json
│   │   ├── old_ship.json
│   │   ├── abandoned_carnival.json
│   │   └── cyber_crypt.json
│   ├── utils/
│   │   ├── file_writer.py     # Auto-file generation
│   │   └── state_manager.py   # Session management
│   └── kiro_generated/        # Auto-generated modules
│
└── frontend/
    ├── src/
    │   ├── App.jsx            # Main application
    │   ├── components/        # React components
    │   ├── styles/            # CSS with glitch effects
    │   └── lib/api.js         # API client
    └── public/
```

## 🔧 API Endpoints

### `POST /start`
Start a new game session
```json
{
  "theme": "haunted_manor"
}
```

### `POST /action`
Perform an action
```json
{
  "session_id": "uuid",
  "action": "look"
}
```

### `GET /map/<session_id>`
Get current map state

### `GET /kiro-files`
List all generated files

### `GET /kiro-files/<filename>`
Get file content

## 🎨 Features

### Dynamic Story Generation
- 4 unique horror themes with 20+ scenes each
- Context-aware scene selection based on player progression
- Score-based narrative adaptation

### Glitch System
- 40% chance to trigger after 4 actions
- Generates corrupted Python modules
- 4 glitch types: Reality Fracture, Temporal Anomaly, Entity Manifestation, Memory Corruption
- Auto-creates files in `backend/kiro_generated/`

### Score System
- **Fear** - Increases with scary events
- **Sanity** - Decreases with disturbing discoveries
- **Discovery** - Increases when finding secrets
- **Danger** - Tracks immediate threats

### Map System
- 7x7 grid exploration
- Track visited rooms
- Visual representation of your journey

## 🎭 Themes

### 🏚️ Haunted Manor
Victorian mansion with dark secrets, ghostly encounters, and reality-bending horrors.

### 🚢 Abandoned Ship
The SS Persephone - a ghost ship trapped between worlds with an impossible crew.

### 🎪 Abandoned Carnival
The Midnight Carnival - where fun never ends, and neither do you.

### 💾 Cyber Crypt
Digital necropolis where dead AIs haunt the network and consciousness is currency.

## 🔥 Kiro Integration

FrankenStory showcases Kiro's capabilities:
- **Autonomous file generation** - Creates Python modules during gameplay
- **Multi-file project structure** - Complex backend/frontend architecture
- **Real-time code creation** - Files appear as you play
- **Template-based generation** - No external APIs needed

## 📊 Tech Stack

**Backend:**
- Flask - REST API
- Python 3.8+ - Core logic
- JSON - Story templates

**Frontend:**
- React 18 - UI framework
- Vite - Build tool
- CSS3 - Glitch effects and animations

## 🎯 Development

### Adding New Themes

1. Create a new JSON file in `backend/themes/`
2. Follow the structure of existing themes
3. Include: intro, scenes (exploration, discovery, danger, chase), puzzles

### Customizing Glitch Events

Edit `backend/glitch_engine.py`:
- Adjust `glitch_threshold` (default: 4 actions)
- Modify `glitch_chance` (default: 40%)
- Add new glitch types

### Modifying File Generation

Edit `backend/utils/file_writer.py`:
- Add new module templates
- Customize corruption patterns
- Change output directory

## 🐛 Troubleshooting

**Backend won't start:**
- Check Python version: `python --version`
- Install dependencies: `pip install -r requirements.txt`
- Verify port 5000 is available

**Frontend won't connect:**
- Ensure backend is running first
- Check CORS settings in `backend/app.py`
- Verify API_BASE in `frontend/src/lib/api.js`

**No glitch events:**
- Perform at least 4 actions
- Check `backend/kiro_generated/` directory exists
- Review console for errors

## 📝 License

MIT License - See LICENSE file

## 🏆 Hackathon Submission

Built for the Kiro AI Coding Agent Hackathon - demonstrating:
- Multi-file project generation
- Autonomous code creation
- Complex state management
- Real-time file system interaction
- Creative AI integration

## 🙏 Credits

Created by the FrankenStory team for Kiro Hackathon 2024

---

**⚠️ WARNING: This game generates files in your system. All generated files are safe Python modules, but please review before executing. ⚠️**

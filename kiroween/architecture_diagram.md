# FrankenStory - Architecture Diagram

## 🏗️ System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                     http://localhost:3000                        │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP/REST
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                      FRONTEND (React/Vite)                       │
├──────────────────────────────────────────────────────────────────┤
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌───────────┐ │
│  │  App.jsx   │  │ SceneCard  │  │  KiroPane  │  │ MapPanel  │ │
│  │            │  │            │  │            │  │           │ │
│  │ Main Game  │  │  Scene     │  │  File      │  │  7x7      │ │
│  │ Controller │  │  Display   │  │  Viewer    │  │  Grid     │ │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  └─────┬─────┘ │
│        │               │               │               │        │
│        └───────────────┴───────────────┴───────────────┘        │
│                            │                                     │
│                    ┌───────▼────────┐                           │
│                    │   api.js       │                           │
│                    │  API Client    │                           │
│                    └───────┬────────┘                           │
└────────────────────────────┼──────────────────────────────────┘
                             │
                             │ REST API Calls
                             │
┌────────────────────────────▼──────────────────────────────────┐
│                   BACKEND (Flask/Python)                       │
│                   http://localhost:5000                        │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │                      app.py (Flask)                       │ │
│  │                                                            │ │
│  │  Routes:                                                   │ │
│  │  • POST /start        - Start new game                    │ │
│  │  • POST /action       - Perform action                    │ │
│  │  • GET  /map/:id      - Get map state                     │ │
│  │  • GET  /session/:id  - Get session data                  │ │
│  │  • GET  /kiro-files   - List generated files              │ │
│  │  • GET  /kiro-files/:name - Get file content              │ │
│  │  • GET  /themes       - List available themes             │ │
│  └────┬─────────────┬─────────────┬──────────────────────────┘ │
│       │             │             │                             │
│  ┌────▼────┐   ┌────▼────┐   ┌───▼──────┐                     │
│  │ Story   │   │ Glitch  │   │  State   │                     │
│  │Generator│   │ Engine  │   │ Manager  │                     │
│  └────┬────┘   └────┬────┘   └───┬──────┘                     │
│       │             │             │                             │
│       │             │             │                             │
│  ┌────▼─────────────▼─────────────▼──────┐                    │
│  │         Core Game Logic                │                    │
│  │                                         │                    │
│  │  • Scene selection & generation        │                    │
│  │  • Score calculation                   │                    │
│  │  • Glitch event triggering             │                    │
│  │  • File generation coordination        │                    │
│  │  • Session persistence                 │                    │
│  └────┬─────────────┬─────────────┬───────┘                   │
│       │             │             │                             │
└───────┼─────────────┼─────────────┼─────────────────────────┘
        │             │             │
        │             │             │
┌───────▼──────┐ ┌────▼────────┐ ┌─▼──────────────┐
│   Themes/    │ │   Utils/    │ │ kiro_generated/│
│              │ │             │ │                 │
│ • haunted_   │ │ • file_     │ │ • glitch_*.py  │
│   manor.json │ │   writer.py │ │   (auto-       │
│ • old_ship   │ │ • state_    │ │    generated)  │
│   .json      │ │   manager   │ │                │
│ • carnival   │ │   .py       │ │ [CREATED AT    │
│   .json      │ │             │ │  RUNTIME]      │
│ • cyber_     │ │             │ │                │
│   crypt.json │ │             │ │                │
└──────────────┘ └─────────────┘ └────────────────┘
```

## 🔄 Data Flow

### 1. Game Start Flow
```
User clicks "BEGIN"
    │
    ▼
Frontend: api.startGame(theme)
    │
    ▼
Backend: POST /start
    │
    ├─► StateManager.create_session()
    │   └─► Creates session JSON
    │
    ├─► StoryGenerator.generate_intro()
    │   └─► Loads theme JSON
    │       └─► Returns intro scene
    │
    └─► Returns: session_id, scene, score, map
        │
        ▼
Frontend: Renders scene, initializes UI
```

### 2. Action Flow
```
User clicks action button (e.g., "LOOK")
    │
    ▼
Frontend: api.performAction(sessionId, action)
    │
    ▼
Backend: POST /action
    │
    ├─► StateManager.get_session()
    │   └─► Loads session from JSON
    │
    ├─► StoryGenerator.generate_scene()
    │   ├─► Selects scene type based on action
    │   ├─► Applies weighted selection
    │   └─► Enhances with score-based effects
    │
    ├─► StateManager.update_map()
    │   └─► Updates position and exploration
    │
    ├─► StateManager.update_score()
    │   └─► Applies score changes
    │
    ├─► StateManager.add_history()
    │   └─► Records action
    │
    ├─► GlitchEngine.should_trigger_glitch()
    │   └─► Checks: action_count >= 4 && random < 0.4
    │       │
    │       └─► IF TRUE:
    │           ├─► GlitchEngine.generate_glitch_event()
    │           │   ├─► Selects glitch type
    │           │   └─► FileWriter.generate_corrupted_module()
    │           │       ├─► Generates Python code
    │           │       └─► Writes to kiro_generated/
    │           │
    │           └─► Returns glitch_status
    │
    └─► Returns: scene, score, map, history, glitch_status
        │
        ▼
Frontend: 
    ├─► Updates scene display
    ├─► Updates score bars
    ├─► Updates map
    ├─► Adds to history
    └─► IF glitch_status:
        ├─► Shows GlitchOverlay
        └─► Refreshes KiroPane file list
```

### 3. File Generation Flow
```
Glitch Event Triggered
    │
    ▼
GlitchEngine.generate_glitch_event()
    │
    ├─► Calculates glitch_level
    │   └─► min(10, glitch_count + 1)
    │
    ├─► FileWriter.generate_corrupted_module()
    │   │
    │   ├─► Selects module type:
    │   │   • Entity Module
    │   │   • Ritual Module
    │   │   • Memory Module
    │   │   • Prophecy Module
    │   │
    │   ├─► Generates Python code with:
    │   │   • Class definitions
    │   │   • Corrupted text (based on level)
    │   │   • Random attributes
    │   │   • Docstrings with metadata
    │   │
    │   └─► Writes to: kiro_generated/glitch_XXXX.py
    │
    └─► Returns:
        • filename
        • glitch type
        • message
        • effect description
```

### 4. Kiro File Viewer Flow
```
KiroPane Component (auto-refreshes every 5s)
    │
    ▼
api.getKiroFiles()
    │
    ▼
Backend: GET /kiro-files
    │
    └─► Lists files in kiro_generated/
        │
        ▼
Frontend: Displays file list
    │
    └─► User clicks file
        │
        ▼
api.getKiroFile(filename)
    │
    ▼
Backend: GET /kiro-files/:filename
    │
    └─► Reads file content
        │
        ▼
Frontend: Displays in code viewer
```

## 🗂️ File Structure Detail

```
FrankenStory/
│
├── backend/
│   ├── app.py                      # Flask application & routes
│   ├── generator.py                # Story generation logic
│   ├── glitch_engine.py            # Glitch event system
│   ├── requirements.txt            # Python dependencies
│   │
│   ├── themes/                     # Story templates
│   │   ├── haunted_manor.json     # 20+ scenes, puzzles
│   │   ├── old_ship.json          # Maritime horror
│   │   ├── abandoned_carnival.json # Carnival horror
│   │   └── cyber_crypt.json       # Digital horror
│   │
│   ├── utils/
│   │   ├── file_writer.py         # Auto-file generation
│   │   └── state_manager.py       # Session management
│   │
│   ├── sessions/                   # Session JSON files (created at runtime)
│   │   └── {uuid}.json            # Per-session state
│   │
│   └── kiro_generated/             # Auto-generated modules
│       └── glitch_*.py            # Created during gameplay
│
└── frontend/
    ├── package.json                # Node dependencies
    ├── vite.config.js              # Vite configuration
    │
    ├── public/
    │   └── index.html              # HTML entry point
    │
    └── src/
        ├── main.jsx                # React entry point
        ├── App.jsx                 # Main application
        │
        ├── components/
        │   ├── SceneCard.jsx       # Scene display & actions
        │   ├── KiroPane.jsx        # File viewer
        │   ├── MapPanel.jsx        # 7x7 grid map
        │   ├── ScorePanel.jsx      # Score bars
        │   └── GlitchOverlay.jsx   # Glitch effects
        │
        ├── styles/
        │   ├── app.css             # Main styles
        │   └── glitch.css          # Glitch animations
        │
        └── lib/
            └── api.js              # API client
```

## 🔧 Component Responsibilities

### Backend Components

**app.py**
- Route handling
- Request/response processing
- CORS configuration
- Component coordination

**generator.py**
- Theme loading
- Scene selection (weighted by progression)
- Scene enhancement (score-based)
- Puzzle management

**glitch_engine.py**
- Glitch trigger logic
- Event type selection
- Score effect calculation
- File generation coordination

**file_writer.py**
- Module template selection
- Code generation
- Text corruption
- File system writing

**state_manager.py**
- Session creation/loading
- State persistence
- Score updates
- Map management
- History tracking

### Frontend Components

**App.jsx**
- Game state management
- API orchestration
- Theme selection
- Component coordination

**SceneCard.jsx**
- Scene rendering
- Action buttons
- Glitch alerts
- Loading states

**KiroPane.jsx**
- File list display
- Auto-refresh (5s interval)
- File content viewer
- File selection

**MapPanel.jsx**
- 7x7 grid rendering
- Position tracking
- Exploration visualization

**ScorePanel.jsx**
- Score bar rendering
- Color coding (red/yellow/green)
- Real-time updates

**GlitchOverlay.jsx**
- Full-screen glitch effect
- Screen shake animation
- Glitch lines
- Warning text

## 🎯 Key Design Patterns

### 1. Template-Based Generation
```
JSON Theme → Generator → Dynamic Scene
```
No AI needed - weighted selection creates variety

### 2. Event-Driven Architecture
```
User Action → State Update → Event Check → File Generation
```
Glitch events trigger autonomously based on game state

### 3. Separation of Concerns
```
Frontend: UI/UX
Backend: Logic/State
File System: Persistence
```
Clean boundaries enable independent development

### 4. Progressive Enhancement
```
Base Scene → Score Enhancement → Glitch Corruption
```
Layers of complexity build on simple foundation

## 📊 State Management

### Session State
```json
{
  "id": "uuid",
  "theme": "haunted_manor",
  "action_count": 7,
  "history": [...],
  "score": {
    "fear": 45,
    "sanity": 62,
    "discovery": 28,
    "danger": 33
  },
  "map": [[...], ...],
  "current_position": [4, 3],
  "visited_rooms": [[3,3], [4,3]],
  "inventory": [],
  "glitch_count": 2
}
```

### Scene Object
```json
{
  "description": "You enter the library...",
  "room_type": "library",
  "choices": ["inspect", "open", "hide"],
  "score_change": {
    "fear": 8,
    "discovery": 10
  }
}
```

### Glitch Event
```json
{
  "triggered": true,
  "level": 3,
  "type": "entity_manifestation",
  "message": "👁️ ENTITY DETECTED...",
  "effect": "An entity module has spawned...",
  "generated_file": "glitch_1234.py",
  "corruption_increase": 12
}
```

## 🚀 Deployment Architecture

```
Development:
├── Backend: localhost:5000
└── Frontend: localhost:3000 (proxies to backend)

Production:
├── Backend: Deployed to Heroku/Railway/Render
├── Frontend: Built and served by backend
└── Static files: Served from /static
```

## 🔐 Security Considerations

1. **File Generation**
   - Only writes to designated folder
   - Validates filenames
   - No user input in file paths

2. **Session Management**
   - UUID-based session IDs
   - No sensitive data in sessions
   - Automatic cleanup possible

3. **API Security**
   - CORS configured
   - Input validation
   - Rate limiting (future)

## 📈 Scalability

**Current:**
- Single-server architecture
- File-based sessions
- Synchronous processing

**Future:**
- Redis for session storage
- Message queue for file generation
- Horizontal scaling with load balancer
- CDN for static assets

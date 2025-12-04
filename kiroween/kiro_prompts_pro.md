# Kiro Prompts for FrankenStory - Advanced Regeneration Guide

This document contains expert-level prompts for using Kiro to extend, modify, and enhance FrankenStory.

## 🎨 Adding New Horror Themes

### Prompt: Create a New Theme
```
Create a new horror theme for FrankenStory called "Asylum of Echoes" in backend/themes/asylum.json

Requirements:
- Follow the exact structure of haunted_manor.json
- Include an intro scene set in an abandoned psychiatric hospital
- Create 5 scenes for each category: exploration, discovery, danger, chase
- Each scene should have: description, room_type, choices array, score_change object
- Include 3 puzzles with solutions and rewards
- Theme should focus on psychological horror and medical horror
- Descriptions should be 2-3 sentences, atmospheric and unsettling
- Score changes should escalate with scene intensity
- Room types should be hospital-themed (ward, surgery, morgue, etc.)
```

### Prompt: Expand Existing Theme
```
Expand the cyber_crypt.json theme with 5 additional "discovery" scenes.

Requirements:
- Match the existing tone and style
- Focus on digital horror and AI consciousness
- Include unique room_types not already used
- Escalate fear and sanity loss appropriately
- Add references to data corruption and virtual reality
- Maintain JSON structure consistency
```

## 🔧 Enhancing Backend Features

### Prompt: Add Puzzle System to API
```
Implement the puzzle system in backend/app.py

Requirements:
1. Add new route: POST /puzzle
   - Takes session_id
   - Returns current puzzle from theme
   - Tracks puzzle state in session

2. Add new route: POST /puzzle/solve
   - Takes session_id and answer
   - Validates against puzzle solution
   - Updates score with reward
   - Marks puzzle as solved

3. Update generator.py to:
   - Track which puzzles have been shown
   - Select puzzles based on difficulty and progression
   - Return puzzle objects with proper structure

4. Update state_manager.py to:
   - Add puzzles_solved array to session
   - Add current_puzzle field
   - Track puzzle attempts

Maintain existing code style and error handling patterns.
```

### Prompt: Add Inventory System
```
Implement a complete inventory system for FrankenStory

Backend changes needed:
1. Update state_manager.py:
   - Add inventory management methods
   - Track item collection in session
   - Validate item usage

2. Update generator.py:
   - Add items to scene descriptions
   - Create item discovery logic
   - Implement item-based scene variations

3. Update app.py:
   - Add POST /inventory/add route
   - Add POST /inventory/use route
   - Add GET /inventory/:session_id route

4. Create backend/items.json:
   - Define 10-15 items per theme
   - Include: name, description, use_effect, theme
   - Items should be horror-themed and useful

Frontend changes needed:
1. Create InventoryPanel.jsx component
2. Add inventory display to App.jsx
3. Implement item usage UI
4. Add item collection notifications

Follow existing code patterns and styling.
```

### Prompt: Advanced Glitch Types
```
Add 4 new glitch types to backend/glitch_engine.py

New glitch types:
1. "code_injection" - Modifies existing game files
2. "timeline_split" - Creates alternate history branches
3. "player_corruption" - Alters player stats randomly
4. "meta_awareness" - Breaks fourth wall, references player

For each type:
- Add to glitch_types array in generate_glitch_event()
- Create unique message and effect text
- Implement special behavior in apply_glitch_effects()
- Generate appropriate file type in file_writer.py

Maintain horror atmosphere and Kiro integration theme.
```

## 🎨 Frontend Enhancements

### Prompt: Add Sound System
```
Implement a complete sound system for FrankenStory frontend

Requirements:
1. Create frontend/src/lib/audio.js:
   - AudioManager class
   - Methods: playSound, playMusic, stopAll, setVolume
   - Support for ambient loops and one-shot effects

2. Create SoundControls.jsx component:
   - Volume sliders for music and effects
   - Mute toggles
   - Sound test buttons

3. Update App.jsx:
   - Initialize AudioManager
   - Play ambient music on game start
   - Trigger sound effects on actions
   - Play glitch sounds on corruption events

4. Add sound triggers to:
   - SceneCard.jsx (action sounds)
   - GlitchOverlay.jsx (glitch static)
   - KiroPane.jsx (file generation sound)

5. Update app.css with sound control styling

Note: Use placeholder audio file paths (we'll add actual files later)
```

### Prompt: Create Achievement System UI
```
Build a complete achievement system for FrankenStory

Backend:
1. Create backend/achievements.py:
   - Define 15-20 achievements
   - Track achievement progress
   - Check achievement completion

2. Update app.py:
   - Add GET /achievements/:session_id route
   - Check achievements after each action
   - Return newly unlocked achievements

3. Update state_manager.py:
   - Add achievements array to session
   - Track achievement progress

Frontend:
1. Create AchievementPanel.jsx:
   - Display achievement list
   - Show locked/unlocked states
   - Progress bars for incremental achievements
   - Unlock animations

2. Create AchievementToast.jsx:
   - Popup notification for new achievements
   - Animated entrance/exit
   - Achievement icon and description

3. Update App.jsx:
   - Integrate achievement checking
   - Show toast on unlock
   - Add achievement panel to UI

Style with horror theme, use green/red color scheme.
```

### Prompt: Mobile-Responsive Layout
```
Make FrankenStory fully mobile-responsive

Requirements:
1. Update frontend/src/styles/app.css:
   - Add media queries for mobile (<768px)
   - Stack panels vertically on mobile
   - Enlarge touch targets (buttons min 44px)
   - Adjust font sizes for readability
   - Optimize map grid for small screens

2. Update components for mobile:
   - SceneCard: Full-width on mobile
   - KiroPane: Collapsible on mobile
   - MapPanel: Smaller grid cells
   - ScorePanel: Horizontal layout on mobile

3. Add hamburger menu for mobile navigation

4. Test on:
   - iPhone SE (375px)
   - iPhone 12 (390px)
   - iPad (768px)

Maintain horror aesthetic and glitch effects on all screen sizes.
```

## 🤖 AI Integration

### Prompt: Integrate Local LLM
```
Add optional local LLM integration for dynamic scene generation

Requirements:
1. Create backend/llm_generator.py:
   - Connect to Ollama API (http://localhost:11434)
   - Implement generate_scene_with_llm() method
   - Fallback to template generation on failure
   - Cache generated scenes

2. Update backend/app.py:
   - Add environment variable: USE_LLM (default: false)
   - Check flag before scene generation
   - Use LLM generator when enabled

3. Create prompt templates:
   - Scene generation prompt
   - Glitch event prompt
   - Puzzle generation prompt

4. Add configuration:
   - Model selection (llama2, mistral, etc.)
   - Temperature setting
   - Max tokens
   - System prompt for horror tone

5. Update README.md with LLM setup instructions

Ensure graceful degradation if LLM unavailable.
```

### Prompt: AI-Powered Glitch Descriptions
```
Use local LLM to generate unique glitch event descriptions

Implementation:
1. Update backend/glitch_engine.py:
   - Add generate_glitch_description_with_llm() method
   - Pass context: theme, glitch_level, player_history
   - Generate 2-3 sentence horror description
   - Fallback to template descriptions

2. Create prompt template:
   - Include theme context
   - Specify horror tone
   - Request specific length
   - Include corruption level

3. Add caching:
   - Store generated descriptions
   - Reuse similar contexts
   - Clear cache on session end

4. Update glitch event structure:
   - Add llm_generated flag
   - Track generation time
   - Log for analysis

Test with multiple themes and glitch levels.
```

## 🔬 Advanced Features

### Prompt: Implement Save/Load System
```
Create a complete save/load system for FrankenStory

Backend:
1. Update backend/app.py:
   - Add POST /save route (returns save_id)
   - Add GET /saves (list all saves)
   - Add POST /load/:save_id (restore session)
   - Add DELETE /save/:save_id

2. Create backend/saves/ directory structure

3. Update state_manager.py:
   - Add save_game() method
   - Add load_game() method
   - Include timestamp and metadata

Frontend:
1. Create SaveLoadModal.jsx:
   - Save game button
   - Load game menu
   - Save slot display (show timestamp, theme, progress)
   - Delete save option

2. Update App.jsx:
   - Add save/load buttons
   - Handle save/load flow
   - Show confirmation messages

3. Add auto-save:
   - Save after each glitch event
   - Save every 10 actions
   - Save on page unload

Style modal with horror theme.
```

### Prompt: Create Theme Editor
```
Build an in-app theme editor for FrankenStory

Requirements:
1. Create ThemeEditor.jsx component:
   - JSON editor with syntax highlighting
   - Live validation
   - Scene preview
   - Template library
   - Export/import functionality

2. Create backend/theme_validator.py:
   - Validate theme JSON structure
   - Check required fields
   - Validate scene format
   - Return detailed errors

3. Add routes to app.py:
   - POST /theme/validate
   - POST /theme/save
   - GET /theme/:name
   - DELETE /theme/:name

4. Features:
   - Duplicate existing theme as starting point
   - Scene builder with form inputs
   - Puzzle creator
   - Test mode (play custom theme)
   - Share theme (export JSON)

5. UI sections:
   - Theme metadata (name, description)
   - Intro scene editor
   - Scene list (exploration, discovery, danger, chase)
   - Puzzle editor
   - Preview panel

Use Monaco Editor or CodeMirror for JSON editing.
```

### Prompt: Multiplayer Foundation
```
Add WebSocket support for future multiplayer features

Backend:
1. Install Flask-SocketIO:
   - Add to requirements.txt
   - Initialize in app.py

2. Create backend/multiplayer.py:
   - Room management
   - Player tracking
   - State synchronization
   - Event broadcasting

3. Add WebSocket events:
   - 'join_room'
   - 'leave_room'
   - 'player_action'
   - 'glitch_event'
   - 'state_update'

4. Update state_manager.py:
   - Support multiple players per session
   - Track individual player scores
   - Shared map state

Frontend:
1. Install socket.io-client

2. Create frontend/src/lib/socket.js:
   - Socket connection management
   - Event listeners
   - Reconnection logic

3. Update App.jsx:
   - Connect to WebSocket
   - Handle real-time updates
   - Show other players on map

4. Create PlayerList.jsx:
   - Show connected players
   - Display player scores
   - Show player positions

This is foundation only - full multiplayer in future phase.
```

## 🎯 Optimization & Testing

### Prompt: Add Comprehensive Testing
```
Create a complete test suite for FrankenStory

Backend tests:
1. Create backend/tests/ directory

2. Create test_generator.py:
   - Test theme loading
   - Test scene selection
   - Test score enhancement
   - Test puzzle generation

3. Create test_glitch_engine.py:
   - Test glitch triggering logic
   - Test file generation
   - Test score effects
   - Mock file system

4. Create test_state_manager.py:
   - Test session creation
   - Test state updates
   - Test map management
   - Test history tracking

5. Create test_api.py:
   - Test all endpoints
   - Test error handling
   - Test CORS
   - Mock dependencies

Frontend tests:
1. Create frontend/src/__tests__/

2. Test components:
   - App.test.jsx
   - SceneCard.test.jsx
   - KiroPane.test.jsx
   - MapPanel.test.jsx

3. Test utilities:
   - api.test.js

Use pytest for backend, Jest/React Testing Library for frontend.
Add GitHub Actions workflow for CI.
```

### Prompt: Performance Optimization
```
Optimize FrankenStory for better performance

Backend optimizations:
1. Add caching:
   - Cache theme JSON in memory
   - Cache scene generation results
   - Use Redis for session storage (optional)

2. Optimize file operations:
   - Batch file writes
   - Async file generation
   - Limit generated file size

3. Add rate limiting:
   - Limit actions per second
   - Prevent spam
   - Add cooldown periods

Frontend optimizations:
1. Code splitting:
   - Lazy load components
   - Split by route
   - Dynamic imports

2. Optimize rendering:
   - Memoize components
   - Use React.memo
   - Optimize re-renders

3. Reduce bundle size:
   - Tree shaking
   - Minification
   - Compress assets

4. Add loading states:
   - Skeleton screens
   - Progressive loading
   - Optimistic updates

Measure before/after with Lighthouse and performance profiling.
```

## 🎨 Visual Enhancements

### Prompt: Advanced Glitch Effects
```
Create more sophisticated glitch effects for FrankenStory

Requirements:
1. Update frontend/src/styles/glitch.css:
   - Add chromatic aberration effect
   - Add screen tearing animation
   - Add pixel sorting effect
   - Add VHS distortion
   - Add CRT scanlines

2. Create multiple glitch intensity levels:
   - Level 1: Subtle flicker
   - Level 2: Color shift
   - Level 3: Screen tear
   - Level 4: Reality distortion
   - Level 5: Complete corruption

3. Update GlitchOverlay.jsx:
   - Accept intensity prop
   - Apply appropriate effects
   - Randomize glitch patterns
   - Add audio-reactive elements

4. Add glitch triggers:
   - On action (subtle)
   - On glitch event (intense)
   - On low sanity (persistent)
   - On high fear (pulsing)

5. Performance considerations:
   - Use CSS transforms (GPU accelerated)
   - Limit simultaneous effects
   - Disable on low-end devices

Reference: glitch art, VHS aesthetics, data moshing
```

### Prompt: Animated Scene Transitions
```
Add smooth transitions between scenes

Implementation:
1. Create SceneTransition.jsx component:
   - Fade in/out
   - Slide transitions
   - Glitch transition
   - Theme-specific transitions

2. Update SceneCard.jsx:
   - Wrap content in transition
   - Trigger on scene change
   - Match transition to action type

3. Add transition types:
   - "look" → Fade
   - "run" → Fast slide
   - "hide" → Shrink/hide
   - "inspect" → Zoom in
   - "open" → Door swing

4. Update app.css:
   - Transition animations
   - Easing functions
   - Duration variables

5. Add preferences:
   - Enable/disable transitions
   - Transition speed setting
   - Reduced motion support

Keep transitions under 500ms for responsiveness.
```

## 📚 Documentation

### Prompt: API Documentation
```
Create comprehensive API documentation for FrankenStory

Requirements:
1. Create docs/API.md:
   - Overview
   - Base URL
   - Authentication (none currently)
   - Rate limiting (future)

2. Document each endpoint:
   - Method and path
   - Request parameters
   - Request body (with JSON examples)
   - Response format (with JSON examples)
   - Error responses
   - Example curl commands

3. Include:
   - POST /start
   - POST /action
   - GET /map/:session_id
   - GET /session/:session_id
   - GET /kiro-files
   - GET /kiro-files/:filename
   - GET /themes

4. Add sequence diagrams for:
   - Game start flow
   - Action flow
   - Glitch event flow

5. Include code examples in:
   - JavaScript (fetch)
   - Python (requests)
   - cURL

Use OpenAPI/Swagger format for machine-readable docs.
```

### Prompt: Developer Guide
```
Create a comprehensive developer guide for FrankenStory

Structure:
1. docs/DEVELOPER_GUIDE.md

2. Sections:
   - Getting Started
   - Architecture Overview
   - Backend Deep Dive
   - Frontend Deep Dive
   - Adding Features
   - Testing
   - Deployment
   - Troubleshooting

3. Include:
   - Code organization principles
   - Naming conventions
   - State management patterns
   - Error handling strategies
   - Performance best practices

4. Add tutorials:
   - Creating a new theme
   - Adding a new glitch type
   - Creating a new component
   - Implementing a new feature

5. Include diagrams:
   - Data flow
   - Component hierarchy
   - State management
   - File structure

6. Add contribution guidelines:
   - Code style
   - Commit messages
   - Pull request process
   - Review checklist

Make it beginner-friendly but comprehensive.
```

## 🚀 Deployment

### Prompt: Docker Deployment
```
Create Docker deployment for FrankenStory

Requirements:
1. Create Dockerfile for backend:
   - Use Python 3.11 slim
   - Install dependencies
   - Copy application files
   - Expose port 5000
   - Set environment variables
   - Run with gunicorn

2. Create Dockerfile for frontend:
   - Use Node 18 alpine
   - Build production bundle
   - Serve with nginx
   - Expose port 80

3. Create docker-compose.yml:
   - Backend service
   - Frontend service
   - Volume for generated files
   - Network configuration
   - Environment variables

4. Create .dockerignore files

5. Add deployment scripts:
   - deploy.sh (build and run)
   - stop.sh (stop containers)
   - logs.sh (view logs)

6. Update README.md with Docker instructions

7. Add health checks:
   - Backend: /health endpoint
   - Frontend: nginx status

Test on clean system to verify.
```

---

## 💡 Tips for Using These Prompts

1. **Be Specific**: Modify prompts to match your exact needs
2. **Provide Context**: Share relevant existing code with Kiro
3. **Iterate**: Start with basic implementation, then enhance
4. **Test Thoroughly**: Verify each change before moving on
5. **Maintain Style**: Keep consistent with existing code patterns
6. **Document Changes**: Update README and docs as you go

## 🎯 Prompt Templates

### Generic Feature Addition
```
Add [FEATURE_NAME] to FrankenStory

Requirements:
- [Requirement 1]
- [Requirement 2]
- [Requirement 3]

Backend changes:
- [Change 1]
- [Change 2]

Frontend changes:
- [Change 1]
- [Change 2]

Follow existing code patterns and styling.
Maintain horror theme and Kiro integration.
```

### Generic Bug Fix
```
Fix [BUG_DESCRIPTION] in FrankenStory

Current behavior:
- [What's happening now]

Expected behavior:
- [What should happen]

Files likely involved:
- [File 1]
- [File 2]

Reproduce steps:
1. [Step 1]
2. [Step 2]
3. [Step 3]

Fix without breaking existing functionality.
Add test to prevent regression.
```

### Generic Refactoring
```
Refactor [COMPONENT/MODULE] in FrankenStory

Current issues:
- [Issue 1]
- [Issue 2]

Goals:
- [Goal 1]
- [Goal 2]

Constraints:
- Maintain existing API
- Don't break functionality
- Improve readability
- Add documentation

Test thoroughly after refactoring.
```

---

**These prompts are designed to work with Kiro's autonomous capabilities. Adjust as needed for your specific use case.**

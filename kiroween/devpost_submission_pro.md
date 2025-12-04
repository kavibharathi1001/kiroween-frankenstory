# FrankenStory - The Living AI Horror Engine

## 🎃 Inspiration

We wanted to create something that truly showcases Kiro's autonomous capabilities - not just generating static code, but creating a living, breathing system that writes itself as you interact with it. Horror was the perfect genre because it thrives on the unexpected, the corrupted, and the uncanny - just like glitched code.

## 🔥 What It Does

FrankenStory is an interactive horror storytelling engine where:

1. **Dynamic Horror Generation** - Choose from 4 unique horror themes (Haunted Manor, Abandoned Ship, Carnival, Cyber Crypt) and experience procedurally-generated scenes that adapt to your actions

2. **Glitch Events** - After 4+ actions, reality fractures. The game generates corrupted Python modules in real-time, creating entities, rituals, memories, and prophecies that manifest in your file system

3. **Score-Based Narrative** - Your fear, sanity, discovery, and danger scores influence the story. Low sanity? Reality starts to blur. High fear? The descriptions become more intense.

4. **Autonomous Code Generation** - Kiro doesn't just run the game - it creates new code files during gameplay, demonstrating true autonomous file system interaction

5. **Map Exploration** - Navigate a 7x7 grid, discovering new rooms and tracking your journey through the nightmare

## 🛠️ How We Built It

**Backend (Python/Flask):**
- Story generation engine with template-based scene selection
- Glitch engine that triggers corruption events
- File writer that autonomously creates Python modules
- State manager for session persistence
- 4 comprehensive JSON theme files with 20+ scenes each

**Frontend (React/Vite):**
- Real-time scene rendering
- Glitch overlay effects with CSS animations
- Kiro file viewer showing generated modules
- Score tracking with visual bars
- Interactive map panel

**Key Technical Achievements:**
- Zero external APIs - completely local generation
- Real-time file system interaction
- Complex state management across sessions
- Dynamic code generation with corruption patterns
- Responsive glitch effects and animations

## 🎯 Challenges We Ran Into

1. **Balancing Randomness and Coherence** - Making procedural generation feel intentional while maintaining unpredictability

2. **Glitch Timing** - Finding the right balance for when glitch events trigger (too often = annoying, too rare = boring)

3. **File Generation Safety** - Ensuring auto-generated code is safe to view but looks authentically corrupted

4. **State Synchronization** - Keeping frontend and backend in sync during rapid action sequences

5. **CSS Glitch Effects** - Creating convincing visual corruption without impacting performance

## 🏆 Accomplishments We're Proud Of

- **Complete Multi-File Architecture** - 30+ files working together seamlessly
- **Autonomous Code Generation** - Real files created during gameplay
- **Four Full Horror Themes** - Each with unique atmosphere and 20+ scenes
- **Zero External Dependencies** - No paid APIs, completely local
- **Polished UI** - Retro terminal aesthetic with modern React
- **Comprehensive Documentation** - README, architecture docs, demo script

## 📚 What We Learned

1. **Template-Based Generation Works** - You don't need GPT-4 to create dynamic content
2. **File System Interaction** - How to safely generate and manage files programmatically
3. **State Management at Scale** - Handling complex game state across sessions
4. **CSS Animation Power** - Creating convincing glitch effects with pure CSS
5. **Kiro's Capabilities** - How to leverage autonomous agents for creative projects

## 🚀 What's Next for FrankenStory

**Immediate Enhancements:**
- Puzzle system integration (already in themes, needs UI)
- Inventory management
- Multiple endings based on score thresholds
- Sound effects and ambient audio
- Save/load game functionality

**Advanced Features:**
- AI-powered scene generation using local LLMs
- Multiplayer horror experiences
- User-created themes and mods
- Achievement system
- Procedural puzzle generation

**Kiro Integration:**
- Generate entire new themes on-the-fly
- Create custom glitch types based on player behavior
- Auto-generate documentation for generated modules
- Self-modifying game logic

## 🎮 Try It Yourself

```bash
# Backend
cd backend
pip install -r requirements.txt
python app.py

# Frontend
cd frontend
npm install
npm run dev
```

Visit `http://localhost:3000` and choose your nightmare!

## 💡 Technical Highlights

**Glitch Engine:**
```python
def generate_glitch_event(self, session_data):
    glitch_level = min(10, session_data["glitch_count"] + 1)
    filename = self.file_writer.generate_corrupted_module(glitch_level, theme)
    # Creates real Python files with corrupted entities
```

**Dynamic Scene Selection:**
```python
def _select_scene(self, scene_list, action_count):
    # Weight selection based on progression
    if action_count < 3:
        weights = [3, 2, 1, 1, 1]  # Early game
    elif action_count < 7:
        weights = [1, 2, 3, 2, 1]  # Mid game
    else:
        weights = [1, 1, 2, 3, 3]  # Late game
```

**Real-Time File Generation:**
- Entity modules with threat levels and attack patterns
- Ritual sequences with corruption factors
- Memory fragments with coherence degradation
- Prophecy engines with distortion mechanics

## 🎨 Design Philosophy

1. **Embrace the Glitch** - Corruption is a feature, not a bug
2. **Show, Don't Tell** - Visual effects reinforce narrative
3. **Player Agency** - Every action has consequences
4. **Emergent Horror** - Fear comes from the unknown and unexpected
5. **Kiro as Co-Creator** - The AI is part of the experience

## 📊 Project Stats

- **30+ Files** - Complete multi-file architecture
- **4 Themes** - 80+ unique scenes total
- **5 Score Metrics** - Fear, sanity, discovery, danger, glitch count
- **7x7 Map** - 49 explorable locations
- **4 Glitch Types** - Reality fracture, temporal anomaly, entity manifestation, memory corruption
- **100% Local** - No external APIs or paid services

## 🏅 Why FrankenStory Wins

1. **Showcases Kiro's Power** - Autonomous file generation, multi-file projects, complex state management
2. **Complete and Polished** - Fully functional, documented, and deployable
3. **Creative Innovation** - Horror + code generation = unique experience
4. **Technical Excellence** - Clean architecture, proper separation of concerns
5. **Extensible Design** - Easy to add themes, glitches, and features

---

**Built with 🔥 for the Kiro AI Coding Agent Hackathon**

*"The code writes itself. Literally."*

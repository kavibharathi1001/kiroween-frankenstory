from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from generator import StoryGenerator
from glitch_engine import GlitchEngine
from utils.state_manager import StateManager

app = Flask(__name__)
CORS(app)

# Initialize components
story_gen = StoryGenerator()
glitch_engine = GlitchEngine()
state_manager = StateManager()

@app.route('/start', methods=['POST'])
def start_game():
    data = request.json
    theme = data.get('theme', 'haunted_manor')
    
    # Validate theme
    available_themes = story_gen.get_available_themes()
    if theme not in available_themes:
        theme = available_themes[0]
    
    # Create new session
    session = state_manager.create_session(theme)
    
    # Generate intro scene
    intro = story_gen.generate_intro(theme)
    
    # Update map
    state_manager.update_map(session["id"], 3, 3, intro["room_type"])
    
    # Add to history
    state_manager.add_history(session["id"], {
        "action": "start",
        "scene": intro["scene"]["description"]
    })
    
    return jsonify({
        "session_id": session["id"],
        "scene": intro["scene"],
        "score": session["score"],
        "map": session["map"],
        "position": session["current_position"],
        "glitch_status": None
    })

@app.route('/action', methods=['POST'])
def perform_action():
    data = request.json
    session_id = data.get('session_id')
    action = data.get('action')
    
    session = state_manager.get_session(session_id)
    if not session:
        return jsonify({"error": "Session not found"}), 404
    
    # Generate scene based on action
    scene = story_gen.generate_scene(session["theme"], action, session)
    
    # Update map position (simulate movement)
    x, y = session["current_position"]
    if action == "run":
        x = min(6, x + 1)
    elif action == "hide":
        y = max(0, y - 1)
    elif action == "open":
        y = min(6, y + 1)
    
    state_manager.update_map(session_id, x, y, scene.get("room_type", "unknown"))
    
    # Update scores
    score_changes = scene.get("score_change", {})
    state_manager.update_score(session_id, score_changes)
    
    # Add to history
    state_manager.add_history(session_id, {
        "action": action,
        "scene": scene["description"]
    })
    
    # Check for glitch event
    session = state_manager.get_session(session_id)
    glitch_status = None
    
    if glitch_engine.should_trigger_glitch(session["action_count"], session["glitch_count"]):
        glitch_event = glitch_engine.generate_glitch_event(session)
        glitch_status = glitch_event
        
        # Apply glitch effects
        glitch_score_changes = glitch_engine.apply_glitch_effects(session, glitch_event)
        state_manager.update_score(session_id, glitch_score_changes)
        
        # Increment glitch count
        session["glitch_count"] += 1
        state_manager.update_session(session_id, {"glitch_count": session["glitch_count"]})
    
    # Get updated session
    session = state_manager.get_session(session_id)
    
    return jsonify({
        "scene": scene,
        "score": session["score"],
        "map": session["map"],
        "position": session["current_position"],
        "history": session["history"][-5:],  # Last 5 actions
        "glitch_status": glitch_status
    })

@app.route('/map/<session_id>', methods=['GET'])
def get_map(session_id):
    session = state_manager.get_session(session_id)
    if not session:
        return jsonify({"error": "Session not found"}), 404
    
    return jsonify({
        "map": session["map"],
        "position": session["current_position"],
        "visited_rooms": session["visited_rooms"]
    })

@app.route('/session/<session_id>', methods=['GET'])
def get_session(session_id):
    session = state_manager.get_session(session_id)
    if not session:
        return jsonify({"error": "Session not found"}), 404
    
    return jsonify(session)

@app.route('/kiro-files', methods=['GET'])
def list_kiro_files():
    kiro_dir = "kiro_generated"
    if not os.path.exists(kiro_dir):
        return jsonify({"files": []})
    
    files = [f for f in os.listdir(kiro_dir) if f.endswith('.py')]
    return jsonify({"files": files})

@app.route('/kiro-files/<filename>', methods=['GET'])
def get_kiro_file(filename):
    kiro_dir = "kiro_generated"
    filepath = os.path.join(kiro_dir, filename)
    
    if not os.path.exists(filepath):
        return jsonify({"error": "File not found"}), 404
    
    with open(filepath, 'r') as f:
        content = f.read()
    
    return jsonify({
        "filename": filename,
        "content": content
    })

@app.route('/themes', methods=['GET'])
def get_themes():
    themes = story_gen.get_available_themes()
    return jsonify({"themes": themes})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

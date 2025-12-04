import json
import os
import uuid
from datetime import datetime

class StateManager:
    def __init__(self, sessions_dir="sessions"):
        self.sessions_dir = sessions_dir
        os.makedirs(sessions_dir, exist_ok=True)
    
    def create_session(self, theme):
        session_id = str(uuid.uuid4())
        session_data = {
            "id": session_id,
            "theme": theme,
            "created_at": datetime.now().isoformat(),
            "action_count": 0,
            "history": [],
            "score": {
                "fear": 0,
                "sanity": 100,
                "discovery": 0,
                "danger": 0
            },
            "map": self._init_map(),
            "current_position": [3, 3],
            "visited_rooms": [[3, 3]],
            "inventory": [],
            "glitch_count": 0
        }
        self._save_session(session_id, session_data)
        return session_data
    
    def _init_map(self):
        return [[{"explored": False, "type": "unknown"} for _ in range(7)] for _ in range(7)]
    
    def get_session(self, session_id):
        filepath = os.path.join(self.sessions_dir, f"{session_id}.json")
        if not os.path.exists(filepath):
            return None
        with open(filepath, 'r') as f:
            return json.load(f)
    
    def update_session(self, session_id, updates):
        session = self.get_session(session_id)
        if not session:
            return None
        session.update(updates)
        self._save_session(session_id, session)
        return session
    
    def _save_session(self, session_id, data):
        filepath = os.path.join(self.sessions_dir, f"{session_id}.json")
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_history(self, session_id, entry):
        session = self.get_session(session_id)
        if session:
            session["history"].append(entry)
            session["action_count"] += 1
            self._save_session(session_id, session)
        return session
    
    def update_score(self, session_id, score_changes):
        session = self.get_session(session_id)
        if session:
            for key, value in score_changes.items():
                session["score"][key] = max(0, min(100, session["score"].get(key, 0) + value))
            self._save_session(session_id, session)
        return session
    
    def update_map(self, session_id, x, y, room_type):
        session = self.get_session(session_id)
        if session and 0 <= x < 7 and 0 <= y < 7:
            session["map"][y][x] = {"explored": True, "type": room_type}
            session["current_position"] = [x, y]
            if [x, y] not in session["visited_rooms"]:
                session["visited_rooms"].append([x, y])
            self._save_session(session_id, session)
        return session

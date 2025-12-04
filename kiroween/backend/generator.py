import json
import random
import os

class StoryGenerator:
    def __init__(self, themes_dir="themes"):
        self.themes_dir = themes_dir
        self.themes = {}
        self._load_themes()
    
    def _load_themes(self):
        for filename in os.listdir(self.themes_dir):
            if filename.endswith('.json'):
                theme_name = filename.replace('.json', '')
                with open(os.path.join(self.themes_dir, filename), 'r') as f:
                    self.themes[theme_name] = json.load(f)
    
    def get_available_themes(self):
        return list(self.themes.keys())
    
    def generate_intro(self, theme):
        if theme not in self.themes:
            theme = random.choice(list(self.themes.keys()))
        
        theme_data = self.themes[theme]
        return {
            "scene": theme_data["intro"],
            "theme": theme,
            "room_type": "entrance"
        }
    
    def generate_scene(self, theme, action, session_data):
        if theme not in self.themes:
            return self._generate_fallback_scene(action)
        
        theme_data = self.themes[theme]
        action_count = session_data.get("action_count", 0)
        
        # Select scene based on action and progression
        if action in ["look", "inspect"]:
            scene = self._select_scene(theme_data["scenes"]["exploration"], action_count)
        elif action in ["open", "unlock"]:
            scene = self._select_scene(theme_data["scenes"]["discovery"], action_count)
        elif action in ["hide", "escape"]:
            scene = self._select_scene(theme_data["scenes"]["danger"], action_count)
        elif action in ["run", "flee"]:
            scene = self._select_scene(theme_data["scenes"]["chase"], action_count)
        else:
            scene = self._select_scene(theme_data["scenes"]["exploration"], action_count)
        
        # Add dynamic elements
        scene = self._enhance_scene(scene, session_data)
        
        return scene
    
    def _select_scene(self, scene_list, action_count):
        # Weight selection based on progression
        if action_count < 3:
            weights = [3, 2, 1, 1, 1]
        elif action_count < 7:
            weights = [1, 2, 3, 2, 1]
        else:
            weights = [1, 1, 2, 3, 3]
        
        weights = weights[:len(scene_list)]
        return random.choices(scene_list, weights=weights, k=1)[0]
    
    def _enhance_scene(self, scene, session_data):
        enhanced = scene.copy()
        
        # Add dynamic fear elements
        fear_level = session_data["score"]["fear"]
        if fear_level > 50:
            enhanced["description"] += " Your heart races. Something feels very wrong."
        if fear_level > 75:
            enhanced["description"] += " You can barely breathe. Panic sets in."
        
        # Add sanity effects
        sanity = session_data["score"]["sanity"]
        if sanity < 50:
            enhanced["description"] += " The edges of your vision blur."
        if sanity < 25:
            enhanced["description"] += " Reality feels thin here. Are you still you?"
        
        return enhanced
    
    def _generate_fallback_scene(self, action):
        return {
            "description": f"You {action} in the darkness. Nothing responds.",
            "room_type": "unknown",
            "choices": ["look", "run", "hide"],
            "score_change": {"fear": 5}
        }
    
    def generate_puzzle(self, theme, difficulty):
        if theme not in self.themes:
            return None
        
        puzzles = self.themes[theme].get("puzzles", [])
        if not puzzles:
            return None
        
        # Filter by difficulty
        suitable = [p for p in puzzles if p.get("difficulty", 1) <= difficulty]
        if not suitable:
            suitable = puzzles
        
        return random.choice(suitable)
    
    def check_puzzle_solution(self, puzzle, answer):
        if not puzzle:
            return False
        
        correct_answer = puzzle.get("solution", "").lower()
        return answer.lower() == correct_answer

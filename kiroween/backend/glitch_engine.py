import random
from utils.file_writer import FileWriter

class GlitchEngine:
    def __init__(self):
        self.file_writer = FileWriter()
        self.glitch_threshold = 4
        self.glitch_chance = 0.4
    
    def should_trigger_glitch(self, action_count, glitch_count):
        if action_count < self.glitch_threshold:
            return False
        
        # Increase chance with more actions
        adjusted_chance = self.glitch_chance + (glitch_count * 0.1)
        return random.random() < adjusted_chance
    
    def generate_glitch_event(self, session_data):
        glitch_level = min(10, session_data["glitch_count"] + 1)
        theme = session_data["theme"]
        
        # Generate corrupted file
        filename = self.file_writer.generate_corrupted_module(glitch_level, theme)
        
        # Generate glitch description
        glitch_types = [
            {
                "type": "reality_fracture",
                "message": "⚠️ REALITY FRACTURE DETECTED ⚠️\nThe walls flicker. Code manifests from nowhere.",
                "effect": "A new module has been written to your system."
            },
            {
                "type": "temporal_anomaly",
                "message": "⏰ TIME DISTORTION ⏰\nYou've been here before. Or will be. The timeline corrupts.",
                "effect": "Kiro has generated a prophecy module."
            },
            {
                "type": "entity_manifestation",
                "message": "👁️ ENTITY DETECTED 👁️\nSomething is watching. It's learning. It's coding.",
                "effect": "An entity module has spawned in your backend."
            },
            {
                "type": "memory_corruption",
                "message": "🧠 MEMORY LEAK 🧠\nYour memories aren't your own. The system remembers differently.",
                "effect": "Memory fragments have been written to disk."
            }
        ]
        
        glitch = random.choice(glitch_types)
        
        return {
            "triggered": True,
            "level": glitch_level,
            "type": glitch["type"],
            "message": glitch["message"],
            "effect": glitch["effect"],
            "generated_file": filename,
            "corruption_increase": random.randint(5, 15)
        }
    
    def apply_glitch_effects(self, session_data, glitch_event):
        # Update scores based on glitch
        score_changes = {
            "fear": glitch_event["corruption_increase"],
            "sanity": -glitch_event["corruption_increase"],
            "danger": random.randint(5, 10)
        }
        
        return score_changes

import json
import os

PROFILE_FILE = "player_profile.json"

class PlayerProfile:
    def __init__(self):
        self.name = "Player"
        self.score = 0
        self.level = 1
        self.load_profile()

    def load_profile(self):
        if os.path.exists(PROFILE_FILE):
            try:
                with open(PROFILE_FILE, "r") as f:
                    data = json.load(f)
                    self.name = data.get("name", self.name)
                    self.score = data.get("score", self.score)
                    self.level = data.get("level", self.level)
            except (json.JSONDecodeError, IOError):
                # If file is corrupted, recreate with defaults
                self.name = "Player"
                self.score = 0
                self.level = 1
                self.save_profile()
        else:
            self.save_profile()

    def save_profile(self):
        try:
            with open(PROFILE_FILE, "w") as f:
                json.dump({
                    "name": self.name,
                    "score": self.score,
                    "level": self.level
                }, f)
        except IOError:
            pass

    def update_score(self, points):
        self.score += points
        self.save_profile()

    def level_up(self):
        self.level += 1
        self.save_profile()

    def set_name(self, new_name):
        self.name = new_name
        self.save_profile()

    def reset(self):
        """Reset score and level to defaults and save to file."""
        self.score = 0
        self.level = 1
        self.save_profile()

    def to_dict(self):
        return {
            "name": self.name,
            "score": self.score,
            "level": self.level
        }

    def from_dict(self, data):
        self.name = data.get("name", self.name)
        self.score = data.get("score", self.score)
        self.level = data.get("level", self.level)
        self.save_profile()
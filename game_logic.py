from story_engine import StoryEngine
from puzzles import get_math_puzzles
import json
import os
from player_profile import PlayerProfile
from utils import validate_input

SAVE_FILE = "savegame.json"

class GameLogic:
    def __init__(self):
        self.profile = PlayerProfile()
        self.puzzles = get_math_puzzles()
        self.current_index = 0
        self.story = StoryEngine()
        self.load_progress()

    def load_progress(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r") as f:
                    data = json.load(f)
                    self.current_index = data.get("current_index", 0)
                    self.story.current_scene = data.get("current_scene", 0)
                    # Optional: load profile details if you want to save them
                    if "profile" in data and hasattr(self.profile, "from_dict"):
                        self.profile.from_dict(data["profile"])
            except (json.JSONDecodeError, IOError):
                self.current_index = 0
                self.story.current_scene = 0

    def save_progress(self):
        try:
            with open(SAVE_FILE, "w") as f:
                json.dump({
                    "current_index": self.current_index,
                    "current_scene": self.story.current_scene,
                    # Optional: save profile details
                    "profile": self.profile.to_dict() if hasattr(self.profile, "to_dict") else {}
                }, f)
        except IOError:
            pass

    def get_current_question(self):
        if self.current_index < len(self.puzzles):
            return self.puzzles[self.current_index]['question']
        else:
            return "Congratulations! You've solved all the puzzles!"

    def get_current_progress(self):
        total = len(self.puzzles)
        if self.current_index < total:
            return f"Puzzle {self.current_index + 1} of {total}"
        else:
            return f"All {total} puzzles completed!"

    def get_current_story(self):
        return self.story.get_current_scene()

    def check_answer(self, user_answer):
        """
        Checks the user's answer.
        Returns:
            - True if correct (and advances to next puzzle)
            - 'completed' if all puzzles solved
            - False if incorrect
        """
        if self.current_index >= len(self.puzzles):
            return "completed"
        
        # Validate user input
        user = validate_input(user_answer)
        correct_answer = str(self.puzzles[self.current_index]["answer"]).strip().lower()
        correct = user == correct_answer

        if correct:
            self.profile.update_score(10)     # Give 10 points
            self.profile.level_up()           # Level up (optional)

            self.current_index += 1
            self.story.next_scene()           # Advance story scene
            self.save_progress()

            if self.current_index >= len(self.puzzles):
                return "completed"
            return True
        else:
            return False

    def reset_progress(self):
        self.current_index = 0
        self.story.reset()
        self.save_progress()
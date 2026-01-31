class StoryEngine:
    def __init__(self):
        # Expanded and immersive story with more scenes, suspense, and flavor
        self.scenes = [
            # Awakening and discovery
            "You awaken in a dimly lit chamber. The cold stone beneath you hints at a place long abandoned. A single locked door looms ahead, its surface etched with unfamiliar runes.",
            "Groggy and confused, you notice a faint glow from the corner. On a dusty table, a flickering candle lights up an old, cryptic note: 'Only the clever may leave. Solve, and you may proceed.'",
            "As your eyes adjust, you see strange symbols on the walls. One glows faintly as you approach, pulsing with a hidden energy.",
            # First puzzle and progression
            "You crack the first puzzle! A soft chime echoes. The door's lock clicks, but it doesn't open fully. Somewhere in the darkness, something shifts.",
            "A hidden compartment opens in the wall, revealing a rusty key and an old photograph of a lighthouse shrouded in mist.",
            "Using the key, you unlock the door a bit further. Beyond it, you find a smaller chamber filled with mechanical gears and an ornate locked box.",
            # Second puzzle and new revelations
            "A ghostly voice whispers: 'Bravery and brains will set you free.' The box requires a code. The next puzzle awaits.",
            "The box opens, revealing a second key and a faded map. The map depicts the room and marks an 'X' near the north wall. Scribbled on the back is a riddle.",
            "You compare the map to the room's layout. Upon pressing a marked stone, a secret panel slides aside, revealing a narrow staircase spiraling upward.",
            # Climbing and tension
            "You climb, each step etched with a riddle. With each solution, the stairwell brightens. Shadows dance around you, but you keep climbing.",
            "At the top, you reach a heavy iron door. It bears a plaque: 'Only those who remember can leave.' The final riddle references the photograph you found earlier.",
            # Escape and revelation
            "Solving the final riddle, the door swings open. Sunlight floods the chamber, blinding you momentarily. As your vision clears, you step outside to freedom.",
            "You turn and see the building behind you—a tall, ancient lighthouse from the photograph. Its light flickers on, scanning the horizon.",
            "As you walk away, you find another note in your pocket: 'This is only the beginning. The true escape lies ahead.'",
            # Epilogue and replayability
            "Congratulations! You've escaped the AI Escape Room. But mysteries remain. Will you return to uncover the lighthouse's secrets?"
        ]
        self.current_scene = 0

    def get_current_scene(self):
        if self.current_scene < len(self.scenes):
            return self.scenes[self.current_scene]
        else:
            return "The End. Your adventure awaits..."

    def next_scene(self):
        if self.current_scene < len(self.scenes) - 1:
            self.current_scene += 1
            return True
        return False

    def reset(self):
        """Restart the story from the beginning."""
        self.current_scene = 0

    def get_progress(self):
        """Returns user story progress for UI."""
        total = len(self.scenes)
        return f"Scene {self.current_scene + 1} of {total}"

    def is_finished(self):
        """Return True if the story has reached the end."""
        return self.current_scene >= len(self.scenes) - 1
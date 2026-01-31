import tkinter as tk
from tkinter import messagebox
from game_logic import GameLogic
from player_profile import PlayerProfile
from utils import print_banner, format_time, log_event

# Optional: Print banner and log events to console/log file
print_banner()
log_event("Game started.")

# Example player profile setup (can be expanded for user input)
profile = PlayerProfile()
profile.set_name("Nero")       # set player name
profile.update_score(10)       # add score points
profile.level_up()             # increase level

print(profile.name, profile.score, profile.level)

def start_game_gui():
    game = GameLogic()

    def update_question():
        question = game.get_current_question()
        question_label.config(text=question)
        progress_label.config(text=game.get_current_progress())
        story = game.get_current_story()
        story_label.config(text=story)
        # Show hint if available, else blank
        hint = getattr(game, "get_hint", lambda: "")()
        if hint:
            hint_label.config(text=f"Hint: {hint}")
            hint_label.pack(pady=5)
        else:
            hint_label.pack_forget()
        answer_entry.delete(0, tk.END)
        answer_entry.focus_set()
        # Show stats
        update_stats()

    def check_user_answer(event=None):
        user_input = answer_entry.get()
        if not user_input.strip():
            messagebox.showwarning("Input Required", "Please enter an answer before submitting.")
            return
        result = game.check_answer(user_input)
        log_event(f"Answer submitted: {user_input} | Result: {result}")
        if result == "completed":
            messagebox.showinfo("🎉 Completed!", "You finished all puzzles! Congrats!")
            root.destroy()
        elif result is True:
            messagebox.showinfo("✅ Correct!", "You solved the puzzle! Moving to next...")
            update_question()
        elif result is False:
            messagebox.showerror("❌ Wrong", "Try again!")

    def reset_game():
        if messagebox.askyesno("Reset", "Do you want to start over? Your progress will be lost."):
            game.reset_progress()
            log_event("Progress reset by user.")
            update_question()

    def update_stats():
        stats_label.config(
            text=f"Player: {profile.name} | Score: {profile.score} | Level: {profile.level}"
        )

    root = tk.Tk()
    root.title("AI Escape Room 🧩")
    root.geometry("800x600")
    root.configure(bg="#1e1e2f")

    # Title
    title = tk.Label(root, text="🔐 AI-Powered Escape Room", font=("Helvetica", 22, "bold"), fg="#ffce00", bg="#1e1e2f")
    title.pack(pady=10)

    # Stats
    stats_label = tk.Label(root, text="", font=("Helvetica", 12, "bold"), fg="#55efc4", bg="#1e1e2f")
    stats_label.pack(pady=2)

    # Progress
    progress_label = tk.Label(root, text="", font=("Helvetica", 12), fg="#a29bfe", bg="#1e1e2f")
    progress_label.pack()

    # Story 
    story_label = tk.Label(root, text="", wraplength = 750, font=("Helvetica", 13, "italic"), fg="#dfe6e9", bg="#1e1e2f", justify="left")
    story_label.pack(pady = 12)

    # Question
    question_label = tk.Label(root, text="", wraplength = 750, font=("Helvetica", 15), fg="white", bg="#1e1e2f")
    question_label.pack(pady = 12)

    # Hint
    hint_label = tk.Label(root, text="", font=("Helvetica", 12, "italic"), fg="#00cec9", bg="#1e1e2f")

    # Entry
    answer_entry = tk.Entry(root, font=("Helvetica", 15), width = 30, justify='center')
    answer_entry.pack(pady = 10)
    answer_entry.focus_set()

    # Buttons
    button_frame = tk.Frame(root, bg="#1e1e2f")
    button_frame.pack(pady = 4)

    submit_button = tk.Button(
        button_frame, text="Submit Answer", command=check_user_answer,
        bg="#00cec9", fg="white", font=("Helvetica", 13, "bold"), width=18
    )
    submit_button.grid(row = 0, column = 0, padx = 6)

    reset_button = tk.Button(
        button_frame, text="Restart Game", command=reset_game,
        bg="#636e72", fg="white", font=("Helvetica", 11, "bold"), width=14
    )
    reset_button.grid(row = 0, column = 1, padx = 6)

    # Bind Enter key to submit
    root.bind('<Return>', check_user_answer)

    update_question()
    root.mainloop()

# To launch the game, call:
# start_game_gui()

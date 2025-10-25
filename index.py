import tkinter as tk
from tkinter import messagebox
import io
import sys

# ----------------------------
# Data: Coding Challenges
# ----------------------------
challenges = [
    {"task": "Print 'Hello World'", "expected_output": "Hello World\n"},
    {"task": "Print the sum of 5 + 7", "expected_output": "12\n"},
    {"task": "Print numbers from 1 to 3 (each on new line)", "expected_output": "1\n2\n3\n"},
    {"task": "Print the length of the string 'Python'", "expected_output": "6\n"}
]

# ----------------------------
# Game Variables
# ----------------------------
score = 0
lives = 3
level = 1

# ----------------------------
# Functions
# ----------------------------
def run_code():
    global score, lives, level

    user_code = code_input.get("1.0", tk.END)
    
    # Capture printed output
    buffer = io.StringIO()
    sys.stdout = buffer

    try:
        exec(user_code)
    except Exception as e:
        sys.stdout = sys.__stdout__
        messagebox.showerror("Error", f"⚠️ Error in your code:\n{e}")
        lives -= 1
        update_status()
        if lives == 0:
            game_over()
        return
    
    sys.stdout = sys.__stdout__
    output = buffer.getvalue()

    expected = challenges[level]["expected_output"]

    if output == expected:
        score += 10
        messagebox.showinfo("Success", "✅ Correct output! Moving to next level.")
        level += 1
        if level < len(challenges):
            load_next_challenge()
        else:
            win_game()
    else:
        lives -= 1
        messagebox.showerror(
            "Incorrect",
            f"❌ Wrong output!\n\nExpected:\n{expected}\n\nYour Output:\n{output}"
        )
        update_status()
        if lives == 0:
            game_over()

def load_next_challenge():
    code_input.delete("1.0", tk.END)
    task_label.config(text=f"Task: {challenges[level]['task']}")
    update_status()

def update_status():
    status_label.config(text=f"Score: {score} | Lives: {lives} | Level: {level + 1}")

def game_over():
    messagebox.showinfo("Game Over", f"💀 Game Over!\nFinal Score: {score}")
    window.destroy()

def win_game():
    messagebox.showinfo("Victory", f"🎉 Congratulations!\nYou completed all levels!\nFinal Score: {score}")
    window.destroy()

# ----------------------------
# Tkinter GUI Setup
# ----------------------------
window = tk.Tk()
window.title("🐍 Python Quest - Code Edition")
window.geometry("650x500")
window.config(bg="#ffffff")

# Title Label
title_label = tk.Label(window, text="🐍 Python Quest - Code Edition", fg="#00ff7f", bg="#fffefe", font=("Consolas", 20, "bold"))
title_label.pack(pady=10)

# Task Label
task_label = tk.Label(window, text=f"Task: {challenges[level]['task']}", fg="white", bg="#1e1e1e", font=("Consolas", 14))
task_label.pack(pady=10)

# Code Input Box
code_input = tk.Text(window, height=10, width=70, bg="#2b2b2b", fg="white", insertbackground="white", font=("Consolas", 12))
code_input.pack(pady=10)

# Run Button
run_button = tk.Button(window, text="▶ Run Code", command=run_code, font=("Consolas", 14), bg="#00ff7f", fg="black", width=15)
run_button.pack(pady=10)

# Status Label
status_label = tk.Label(window, text=f"Score: {score} | Lives: {lives} | Level: {level + 1}", fg="white", bg="#1e1e1e", font=("Consolas", 12))
status_label.pack(pady=10)

# Start GUI
window.mainloop()

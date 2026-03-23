import tkinter as tk
from tkinter import messagebox
import subprocess

def schedule_shutdown():
    minutes = time_entry.get()
    
    # Validate that the user entered a number
    if not minutes.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a valid number of minutes.")
        return
    
    try:
        # Executes the standard Linux shutdown command with a delay
        subprocess.run(["shutdown", f"+{minutes}"], check=True)
        messagebox.showinfo("Scheduled", f"System will power off in {minutes} minutes.")
    except subprocess.CalledProcessError:
        messagebox.showerror("Error", "Failed to schedule shutdown. You may need elevated permissions.")

def cancel_shutdown():
    try:
        # The -c flag cancels any pending shutdown
        subprocess.run(["shutdown", "-c"], check=True)
        messagebox.showinfo("Cancelled", "Scheduled shutdown has been cancelled.")
    except subprocess.CalledProcessError:
        messagebox.showerror("Error", "Failed to cancel the shutdown.")

# --- GUI Setup ---
root = tk.Tk()
root.title("Power Timer")
root.geometry("480x250")
root.resizable(False, False)

# Instruction Label
tk.Label(root, text="Shut down in (minutes):", font=("Arial", 11)).pack(pady=15)

# Input Field
time_entry = tk.Entry(root, width=10, font=("Arial", 12), justify="center")
time_entry.pack()

# Button Layout
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Schedule", command=schedule_shutdown, width=10).pack(side=tk.LEFT, padx=10)
tk.Button(btn_frame, text="Cancel", command=cancel_shutdown, width=10).pack(side=tk.RIGHT, padx=10)

# Run the app
root.mainloop()
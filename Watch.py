# ==============================
# Advanced Digital Watch Program
# Developed for Learning Purpose
# Features:
# 1. Live Clock
# 2. Date Display
# 3. Stopwatch
# 4. Alarm
# 5. 12/24 Hour Format Toggle
# ==============================

import tkinter as tk
from tkinter import messagebox
import time
import datetime
import threading
import winsound   # For alarm sound (Windows only)

# -------------------------------
# Main Window Setup
# -------------------------------
root = tk.Tk()
root.title("Advanced Digital Watch")
root.geometry("500x500")
root.config(bg="black")

# Global Variables
is_24_hour = True
stopwatch_running = False
stopwatch_time = 0


# -------------------------------
# CLOCK FUNCTION
# -------------------------------
def update_clock():
    global is_24_hour

    if is_24_hour:
        current_time = time.strftime("%H:%M:%S")
    else:
        current_time = time.strftime("%I:%M:%S %p")

    current_date = datetime.datetime.now().strftime("%A, %d %B %Y")

    time_label.config(text=current_time)
    date_label.config(text=current_date)

    root.after(1000, update_clock)


# -------------------------------
# TOGGLE TIME FORMAT
# -------------------------------
def toggle_format():
    global is_24_hour
    is_24_hour = not is_24_hour


# -------------------------------
# STOPWATCH FUNCTION
# -------------------------------
def start_stopwatch():
    global stopwatch_running
    stopwatch_running = True
    run_stopwatch()


def stop_stopwatch():
    global stopwatch_running
    stopwatch_running = False


def reset_stopwatch():
    global stopwatch_time
    stopwatch_time = 0
    stopwatch_label.config(text="00:00:00")


def run_stopwatch():
    global stopwatch_time

    if stopwatch_running:
        stopwatch_time += 1
        hours = stopwatch_time // 3600
        minutes = (stopwatch_time % 3600) // 60
        seconds = stopwatch_time % 60

        stopwatch_label.config(text=f"{hours:02}:{minutes:02}:{seconds:02}")
        root.after(1000, run_stopwatch)


# -------------------------------
# ALARM FUNCTION
# -------------------------------
def set_alarm():
    alarm_time = alarm_entry.get()
    threading.Thread(target=alarm_thread, args=(alarm_time,)).start()


def alarm_thread(alarm_time):
    while True:
        current_time = time.strftime("%H:%M:%S")
        if current_time == alarm_time:
            winsound.Beep(1000, 1000)
            messagebox.showinfo("Alarm", "Time's Up!")
            break
        time.sleep(1)


# -------------------------------
# GUI DESIGN
# -------------------------------

# Time Label
time_label = tk.Label(root, font=("Helvetica", 40), fg="cyan", bg="black")
time_label.pack(pady=10)

# Date Label
date_label = tk.Label(root, font=("Helvetica", 15), fg="white", bg="black")
date_label.pack()

# Toggle Button
toggle_btn = tk.Button(root, text="Toggle 12/24 Hour Format", command=toggle_format)
toggle_btn.pack(pady=10)

# -------------------------------
# Stopwatch Section
# -------------------------------
stopwatch_label = tk.Label(root, text="00:00:00", font=("Helvetica", 30), fg="yellow", bg="black")
stopwatch_label.pack(pady=10)

start_btn = tk.Button(root, text="Start", command=start_stopwatch)
start_btn.pack()

stop_btn = tk.Button(root, text="Stop", command=stop_stopwatch)
stop_btn.pack()

reset_btn = tk.Button(root, text="Reset", command=reset_stopwatch)
reset_btn.pack()

# -------------------------------
# Alarm Section
# -------------------------------
alarm_label = tk.Label(root, text="Set Alarm (HH:MM:SS)", fg="white", bg="black")
alarm_label.pack(pady=5)

alarm_entry = tk.Entry(root)
alarm_entry.pack()

alarm_btn = tk.Button(root, text="Set Alarm", command=set_alarm)
alarm_btn.pack(pady=5)

# Start Clock
update_clock()

# Run Application
root.mainloop()
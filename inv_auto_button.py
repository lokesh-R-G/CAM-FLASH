import serial
import time
import threading
import subprocess
import tkinter as tk

# ---------------- SERIAL CONFIG ----------------
PORT = "COM8"       # CHANGE THIS
BAUD = 9600

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)       # Allow Arduino reset

# ---------------- CAMERA CONFIG ----------------
CAMERA_FOCUS_DELAY = 1.0

# ---------------- SEQUENCE CONFIG ----------------
LED_COUNT = 48
LED_ON_DURATION = 4.0
CAMERA_SCRIPT_WSL = "/mnt/l/projects/cpp/camera.py"
CAMERA_CMD = ["wsl", "python3", CAMERA_SCRIPT_WSL]

# ---------------- CONTROL FLAG ----------------
running = False
thread = None

# ---------------- SEQUENCE FUNCTION ----------------
def led_sequence():
    global running
    while running:
        for ch in range(LED_COUNT):
            if not running:
                break

            # LED ON
            ser.write(f"ON {ch}\n".encode())
            print(f"LED {ch} ON")

            # Let LED glow before focusing
            for _ in range(int(LED_ON_DURATION * 10)):
                if not running:
                    break
                time.sleep(0.1)

            # Let camera focus
            for _ in range(int(CAMERA_FOCUS_DELAY * 10)):
                if not running:
                    break
                time.sleep(0.1)

            # Trigger one capture for this LED
            subprocess.run(CAMERA_CMD, check=False)
            print(f"Camera trigger for LED {ch}")

            # LED OFF
            ser.write(f"OFF {ch}\n".encode())
            print(f"LED {ch} OFF")

            time.sleep(0.2)

# ---------------- BUTTON ACTIONS ----------------
def start_sequence():
    global running, thread
    if not running:
        running = True
        thread = threading.Thread(target=led_sequence, daemon=True)
        thread.start()
        status_label.config(text="Status: RUNNING", fg="green")
        print("Sequence STARTED")

def stop_sequence():
    global running
    running = False
    status_label.config(text="Status: STOPPED", fg="red")
    print("Sequence STOPPED")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("PCA9685 Sequential LED Control")

tk.Label(root, text="Sequential LED Controller", font=("Arial", 14)).pack(pady=10)

start_btn = tk.Button(
    root, text="ON (Start Sequence)",
    bg="green", fg="white",
    width=25, height=2,
    command=start_sequence
)
start_btn.pack(pady=5)

stop_btn = tk.Button(
    root, text="OFF (Stop Sequence)",
    bg="red", fg="white",
    width=25, height=2,
    command=stop_sequence
)
stop_btn.pack(pady=5)

status_label = tk.Label(root, text="Status: STOPPED", fg="red", font=("Arial", 12))
status_label.pack(pady=10)

root.mainloop()

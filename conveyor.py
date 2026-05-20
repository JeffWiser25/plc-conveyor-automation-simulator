# Conveyor Automation Simulator
# Daryl Sweeney
# Simple PLC-style conveyor simulation using Python and Tkinter

# GUI library
import tkinter as tk

# Used to randomly generate item types
import random

# Used for logging system events to CSV
import csv

# Used for timestamps in the log file
from datetime import datetime


# Main conveyor system class
class ConveyorSimulator:

    # Runs when the program starts
    def __init__(self, root):

        # Main window
        self.root = root

        # Window title
        self.root.title("PLC-Style Conveyor Simulator by Daryl Sweeney")

        # System states
        self.running = False
        self.emergency = False

        # Counters
        self.accepted = 0
        self.rejected = 0

        # Main system status text
        self.status = tk.Label(
            root,
            text="System Stopped",
            font=("Arial", 18)
        )
        self.status.pack(pady=10)

        # Shows what item is currently detected
        self.item_label = tk.Label(
            root,
            text="No item detected",
            font=("Arial", 14)
        )
        self.item_label.pack(pady=10)

        # Accepted / rejected counter display
        self.counter_label = tk.Label(
            root,
            text="Accepted: 0 | Rejected: 0",
            font=("Arial", 14)
        )
        self.counter_label.pack(pady=10)

        # Start button
        self.start_button = tk.Button(
            root,
            text="START",
            width=15,
            command=self.start
        )
        self.start_button.pack(pady=5)

        # Stop button
        self.stop_button = tk.Button(
            root,
            text="STOP",
            width=15,
            command=self.stop
        )
        self.stop_button.pack(pady=5)

        # Emergency stop button
        self.estop_button = tk.Button(
            root,
            text="EMERGENCY STOP",
            width=20,
            bg="red",
            fg="white",
            command=self.estop
        )
        self.estop_button.pack(pady=10)

        # Reset button
        self.reset_button = tk.Button(
            root,
            text="RESET",
            width=15,
            command=self.reset
        )
        self.reset_button.pack(pady=5)

        # Make the log file
        self.create_log()

    # Creates the CSV log file
    def create_log(self):

        with open("logs.csv", "w", newline="") as file:

            writer = csv.writer(file)

            # Column titles
            writer.writerow(["Time", "Event"])

    # Adds events to the CSV file
    def log_event(self, event):

        with open("logs.csv", "a", newline="") as file:

            writer = csv.writer(file)

            current_time = datetime.now().strftime("%H:%M:%S")

            writer.writerow([current_time, event])

    # Starts the conveyor
    def start(self):

        # Only allow start if emergency stop is not active
        if not self.emergency:

            self.running = True

            self.status.config(
                text="Conveyor Running",
                fg="green"
            )

            self.log_event("System started")

            # Begin item processing loop
            self.process_item()

    # Stops conveyor normally
    def stop(self):

        self.running = False

        self.status.config(
            text="System Stopped",
            fg="black"
        )

        self.item_label.config(
            text="No item detected"
        )

        self.log_event("System stopped")

    # Emergency stop system
    def estop(self):

        self.running = False

        self.emergency = True

        self.status.config(
            text="EMERGENCY STOP ACTIVE",
            fg="red"
        )

        self.item_label.config(
            text="System locked"
        )

        self.log_event("Emergency stop pressed")

    # Reset system after emergency stop
    def reset(self):

        self.emergency = False

        self.running = False

        self.status.config(
            text="System Reset",
            fg="blue"
        )

        self.item_label.config(
            text="Ready to start"
        )

        self.log_event("System reset")

    # Main conveyor process
    def process_item(self):

        # Stop processing if system is stopped
        if not self.running:
            return

        # Random item generation
        item = random.choice([
            "plastic",
            "metal",
            "plastic",
            "plastic",
            "faulty"
        ])

        # Plastic items accepted
        if item == "plastic":

            self.accepted += 1

            self.item_label.config(
                text="Plastic item accepted",
                fg="green"
            )

            self.log_event("Plastic item accepted")

        # Metal items rejected
        elif item == "metal":

            self.rejected += 1

            self.item_label.config(
                text="Metal item rejected",
                fg="orange"
            )

            self.log_event("Metal item rejected")

        # Faulty items rejected
        else:

            self.rejected += 1

            self.item_label.config(
                text="Faulty item rejected",
                fg="red"
            )

            self.log_event("Faulty item rejected")

        # Update counters
        self.counter_label.config(
            text=f"Accepted: {self.accepted} | Rejected: {self.rejected}"
        )

        # Run process_item again after 1.5 seconds
        self.root.after(1500, self.process_item)


# Main program starts here

# Create tkinter window
root = tk.Tk()

# Create conveyor simulator object
app = ConveyorSimulator(root)

# Keep window running
root.mainloop()
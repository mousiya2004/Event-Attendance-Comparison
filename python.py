import tkinter as tk
from tkinter import messagebox, scrolledtext


# ===============================
# Event Participation System
# ===============================

# -------- Data Storage Module --------
class DataStorage:
    def __init__(self):
        self.events = {}  # Dictionary: event_name -> set(participants)

    def add_event(self, event_name):
        if event_name not in self.events:
            self.events[event_name] = set()

    def add_participant(self, event_name, participant):
        self.add_event(event_name)
        self.events[event_name].add(participant)

    def get_event_participants(self, event_name):
        return self.events.get(event_name, set())

    def get_all_events(self):
        return self.events


# -------- Set Operation Module --------
class SetOperations:
    def __init__(self, storage):
        self.storage = storage

    def union(self, event1, event2):
        return self.storage.get_event_participants(event1) | self.storage.get_event_participants(event2)

    def intersection(self, event1, event2):
        return self.storage.get_event_participants(event1) & self.storage.get_event_participants(event2)

    def difference(self, event1, event2):
        return self.storage.get_event_participants(event1) - self.storage.get_event_participants(event2)


# -------- Analysis Module --------
class Analysis:
    def __init__(self, storage):
        self.storage = storage

    def most_popular_event(self):
        events = self.storage.get_all_events()
        if not events:
            return None, 0

        max_event = max(events, key=lambda e: len(events[e]))
        return max_event, len(events[max_event])

    def participant_frequency(self):
        freq = {}
        for event, participants in self.storage.get_all_events().items():
            for p in participants:
                freq[p] = freq.get(p, 0) + 1
        return freq


# -------- GUI Application --------
class EventParticipationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Event Participation System")
        self.root.geometry("800x700")
        self.root.config(bg="#f4f6f8")

        self.storage = DataStorage()
        self.set_ops = SetOperations(self.storage)
        self.analysis = Analysis(self.storage)

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="Event Participation System",
            font=("Arial", 20, "bold"),
            bg="#f4f6f8",
            fg="#2c3e50"
        )
        title.pack(pady=10)

        # -------- Add Event Frame --------
        add_frame = tk.LabelFrame(self.root, text="Add Event", font=("Arial", 12, "bold"), padx=10, pady=10, bg="#ffffff")
        add_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(add_frame, text="Event Name:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.event_entry = tk.Entry(add_frame, width=30, font=("Arial", 11))
        self.event_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(add_frame, text="Participants (comma-separated):", font=("Arial", 11), bg="#ffffff").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.participants_entry = tk.Entry(add_frame, width=50, font=("Arial", 11))
        self.participants_entry.grid(row=1, column=1, padx=5, pady=5)

        add_btn = tk.Button(add_frame, text="Add Event", font=("Arial", 11, "bold"), bg="#3498db", fg="white", command=self.add_event)
        add_btn.grid(row=2, column=0, columnspan=2, pady=10)

        # -------- Display Events Frame --------
        display_frame = tk.LabelFrame(self.root, text="Events and Participants", font=("Arial", 12, "bold"), padx=10, pady=10, bg="#ffffff")
        display_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.events_display = scrolledtext.ScrolledText(display_frame, height=10, font=("Arial", 11))
        self.events_display.pack(fill="both", expand=True)

        show_btn = tk.Button(display_frame, text="Show Events", font=("Arial", 11, "bold"), bg="#27ae60", fg="white", command=self.show_events)
        show_btn.pack(pady=10)

        # -------- Set Operations Frame --------
        set_frame = tk.LabelFrame(self.root, text="Set Operations", font=("Arial", 12, "bold"), padx=10, pady=10, bg="#ffffff")
        set_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(set_frame, text="First Event:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=0, padx=5, pady=5)
        self.event1_entry = tk.Entry(set_frame, width=25, font=("Arial", 11))
        self.event1_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(set_frame, text="Second Event:", font=("Arial", 11), bg="#ffffff").grid(row=0, column=2, padx=5, pady=5)
        self.event2_entry = tk.Entry(set_frame, width=25, font=("Arial", 11))
        self.event2_entry.grid(row=0, column=3, padx=5, pady=5)

        union_btn = tk.Button(set_frame, text="Union", font=("Arial", 11, "bold"), bg="#8e44ad", fg="white", command=self.show_union)
        union_btn.grid(row=1, column=0, padx=5, pady=10)

        inter_btn = tk.Button(set_frame, text="Intersection", font=("Arial", 11, "bold"), bg="#d35400", fg="white", command=self.show_intersection)
        inter_btn.grid(row=1, column=1, padx=5, pady=10)

        diff_btn = tk.Button(set_frame, text="Difference (E1 - E2)", font=("Arial", 11, "bold"), bg="#c0392b", fg="white", command=self.show_difference)
        diff_btn.grid(row=1, column=2, columnspan=2, padx=5, pady=10)

        self.set_result_display = scrolledtext.ScrolledText(set_frame, height=6, font=("Arial", 11))
        self.set_result_display.grid(row=2, column=0, columnspan=4, padx=5, pady=10, sticky="we")

        # -------- Analysis Frame --------
        analysis_frame = tk.LabelFrame(self.root, text="Analysis", font=("Arial", 12, "bold"), padx=10, pady=10, bg="#ffffff")
        analysis_frame.pack(fill="both", expand=True, padx=20, pady=10)

        analysis_btn = tk.Button(analysis_frame, text="Show Analysis", font=("Arial", 11, "bold"), bg="#16a085", fg="white", command=self.show_analysis)
        analysis_btn.pack(pady=10)

        self.analysis_display = scrolledtext.ScrolledText(analysis_frame, height=10, font=("Arial", 11))
        self.analysis_display.pack(fill="both", expand=True)

    # -------- Functions --------
    def add_event(self):
        event_name = self.event_entry.get().strip()
        participants = self.participants_entry.get().strip()

        if not event_name or not participants:
            messagebox.showwarning("Input Error", "Please enter both event name and participants.")
            return

        participant_list = participants.split(",")

        for p in participant_list:
            self.storage.add_participant(event_name, p.strip())

        messagebox.showinfo("Success", f"Event '{event_name}' added successfully!")

        self.event_entry.delete(0, tk.END)
        self.participants_entry.delete(0, tk.END)

    def show_events(self):
        self.events_display.delete(1.0, tk.END)
        events = self.storage.get_all_events()

        if not events:
            self.events_display.insert(tk.END, "No events available.\n")
            return

        self.events_display.insert(tk.END, "--- Events and Participants ---\n\n")
        for event, participants in events.items():
            self.events_display.insert(tk.END, f"{event}: {', '.join(participants)}\n")

    def get_selected_events(self):
        e1 = self.event1_entry.get().strip()
        e2 = self.event2_entry.get().strip()

        if not e1 or not e2:
            messagebox.showwarning("Input Error", "Please enter both event names for set operations.")
            return None, None

        return e1, e2

    def show_union(self):
        e1, e2 = self.get_selected_events()
        if e1 and e2:
            result = self.set_ops.union(e1, e2)
            self.set_result_display.delete(1.0, tk.END)
            self.set_result_display.insert(tk.END, f"Union of {e1} and {e2}:\n{', '.join(result)}")

    def show_intersection(self):
        e1, e2 = self.get_selected_events()
        if e1 and e2:
            result = self.set_ops.intersection(e1, e2)
            self.set_result_display.delete(1.0, tk.END)
            self.set_result_display.insert(tk.END, f"Intersection of {e1} and {e2}:\n{', '.join(result)}")

    def show_difference(self):
        e1, e2 = self.get_selected_events()
        if e1 and e2:
            result = self.set_ops.difference(e1, e2)
            self.set_result_display.delete(1.0, tk.END)
            self.set_result_display.insert(tk.END, f"Difference ({e1} - {e2}):\n{', '.join(result)}")

    def show_analysis(self):
        self.analysis_display.delete(1.0, tk.END)

        popular_event, count = self.analysis.most_popular_event()
        freq = self.analysis.participant_frequency()

        self.analysis_display.insert(tk.END, "--- Analysis ---\n\n")

        if popular_event:
            self.analysis_display.insert(tk.END, f"Most Popular Event: {popular_event} ({count} participants)\n\n")
        else:
            self.analysis_display.insert(tk.END, "No events found.\n")
            return

        self.analysis_display.insert(tk.END, "Participant Frequency:\n")
        for p, c in freq.items():
            self.analysis_display.insert(tk.END, f"{p}: {c} events\n")


# -------- Run Program --------
if __name__ == "__main__":
    root = tk.Tk()
    app = EventParticipationApp(root)
    root.mainloop()
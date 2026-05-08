import customtkinter as ctk
from PIL import ImageGrab
import time
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class AutoScreenshotApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("URL Scanner Pro v6.0 - Auto Watcher")
        self.geometry("700x850")

        ctk.CTkLabel(self, text="Security & Auto-Monitoring System", font=("Arial", 26, "bold")).pack(pady=20)

        self.watch_var = ctk.BooleanVar(value=True)
        self.watch_switch = ctk.CTkSwitch(self, text="Enable Real-time Auto Scan", variable=self.watch_var, font=("Arial", 12))
        self.watch_switch.pack(pady=10)

        self.url_entry = ctk.CTkEntry(self, placeholder_text="Enter URL manually or copy any link...", width=500, height=45)
        self.url_entry.pack(pady=15)

        self.check_button = ctk.CTkButton(self, text="Manual Scan Now", height=45, font=("Arial", 14, "bold"))
        self.check_button.pack(pady=10)

        self.result_frame = ctk.CTkFrame(self, corner_radius=15)
        self.result_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        self.status_label = ctk.CTkLabel(self.result_frame, text="Radar Active... 📡", font=("Arial", 20, "bold"))
        self.status_label.pack(pady=15)

        self.details_box = ctk.CTkTextbox(self.result_frame, width=600, height=350, font=("Consolas", 12))
        self.details_box.pack(pady=15, padx=15)
        self.details_box.configure(state="disabled")

        self.after(1000, self.start_sequence)

    def grab_app(self, filename):
        self.update()
        time.sleep(0.2)
        x = self.winfo_rootx()
        y = self.winfo_rooty()
        w = self.winfo_width()
        h = self.winfo_height()
        ImageGrab.grab(bbox=(x, y, x+w, y+h)).save(filename)

    def start_sequence(self):
        # Slide 1: Main UI
        self.grab_app("slide1.png")
        self.after(500, self.seq2)

    def seq2(self):
        # Slide 2: Auto Scan feature
        self.watch_var.set(False)
        self.update()
        time.sleep(0.2)
        self.watch_var.set(True)
        self.grab_app("slide2.png")
        self.after(500, self.seq3)

    def seq3(self):
        # Slide 3: Entering URL
        self.url_entry.insert(0, "https://github.com/login")
        self.grab_app("slide3.png")
        self.after(500, self.seq4)

    def seq4(self):
        # Slide 4: Analysis
        self.status_label.configure(text="Analyzing Copied Link... ⚡", text_color="white")
        self.grab_app("slide4.png")
        self.after(500, self.seq5)

    def seq5(self):
        # Slide 5: Safe Result
        self.status_label.configure(text="URL seems safe to use ✅", text_color="#2ecc71")
        self.details_box.configure(state="normal")
        self.details_box.insert("0.0", "=== [ Smart Scan Report ] ===\n\n🚩 Global Threats Detected: 0\n✅ Clean/Harmless Ratings: 94\n")
        self.details_box.configure(state="disabled")
        self.grab_app("slide5.png")
        self.after(500, self.seq6)

    def seq6(self):
        # Slide 6: Malicious URL Entry
        self.url_entry.delete(0, 'end')
        self.url_entry.insert(0, "http://malicious-site.com/login")
        self.status_label.configure(text="Analyzing Copied Link... ⚡", text_color="white")
        self.details_box.configure(state="normal")
        self.details_box.delete("0.0", "end")
        self.details_box.configure(state="disabled")
        self.grab_app("slide6.png")
        self.after(500, self.seq7)

    def seq7(self):
        # Slide 7: Malicious Result
        self.status_label.configure(text="DANGER! Do not open ❌", text_color="#ff4d4d")
        self.details_box.configure(state="normal")
        self.details_box.insert("0.0", "=== [ Smart Scan Report ] ===\n\n🚩 Global Threats Detected: 12\n✅ Clean/Harmless Ratings: 65\n")
        self.details_box.configure(state="disabled")
        self.grab_app("slide7.png")
        self.after(500, self.seq8)

    def seq8(self):
        # Slide 8: Heuristic Warning
        self.url_entry.delete(0, 'end')
        self.url_entry.insert(0, "http://paypal.com@hacker-server.net")
        self.status_label.configure(text="DANGER! Do not open ❌", text_color="#ff4d4d")
        self.details_box.configure(state="normal")
        self.details_box.delete("0.0", "end")
        self.details_box.insert("0.0", "=== [ Smart Scan Report ] ===\n\n🚩 Global Threats Detected: 2\n✅ Clean/Harmless Ratings: 70\n\n⚠️ WARNING: Deceptive '@' symbol detected in the URL!")
        self.details_box.configure(state="disabled")
        self.grab_app("slide8.png")
        self.after(1000, self.destroy)

if __name__ == "__main__":
    app = AutoScreenshotApp()
    app.mainloop()

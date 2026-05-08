import customtkinter as ctk
from tkinter import messagebox
import re
import requests
import threading
import time
import pyperclip  # Library for monitoring the clipboard

# Appearance Settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Note: Keeping the API Key as is, though it's better to use environment variables for security.
VT_API_KEY = "3a2a6dfba2b254580e7cb284c89a360aaa12b9c635ae9123f6ab70624a3bb1cc"

class URLScannerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("URL Scanner Pro v6.0 - Auto Watcher")
        self.geometry("700x850")

        self.last_clipboard_url = ""  # Store last scanned URL to prevent loops

        # UI Components
        ctk.CTkLabel(self, text="Security & Auto-Monitoring System", font=("Arial", 26, "bold")).pack(pady=20)

        # Toggle switch for Auto-Monitoring
        self.watch_var = ctk.BooleanVar(value=True)
        self.watch_switch = ctk.CTkSwitch(self, text="Enable Real-time Auto Scan", variable=self.watch_var, font=("Arial", 12))
        self.watch_switch.pack(pady=10)

        self.url_entry = ctk.CTkEntry(self, placeholder_text="Enter URL manually or copy any link...", width=500, height=45)
        self.url_entry.pack(pady=15)

        self.check_button = ctk.CTkButton(self, text="Manual Scan Now", command=self.analyze_url, height=45, font=("Arial", 14, "bold"))
        self.check_button.pack(pady=10)

        self.result_frame = ctk.CTkFrame(self, corner_radius=15)
        self.result_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        self.status_label = ctk.CTkLabel(self.result_frame, text="Radar Active... 📡", font=("Arial", 20, "bold"))
        self.status_label.pack(pady=15)

        self.details_box = ctk.CTkTextbox(self.result_frame, width=600, height=350, font=("Consolas", 12))
        self.details_box.pack(pady=15, padx=15)
        self.details_box.configure(state="disabled")

        # Start background monitoring thread
        self.stop_thread = False
        threading.Thread(target=self.monitor_clipboard, daemon=True).start()

    def monitor_clipboard(self):
        """Background function to watch the clipboard"""
        while not self.stop_thread:
            if self.watch_var.get():  # If switch is ON
                try:
                    current_content = pyperclip.paste().strip()
                    # Validate if content is a URL and not scanned yet
                    if current_content.startswith(('http://', 'https://', 'www.')) and current_content != self.last_clipboard_url:
                        self.last_clipboard_url = current_content
                        # Update entry in the main thread
                        self.url_entry.delete(0, 'end')
                        self.url_entry.insert(0, current_content)
                        # Trigger analysis
                        self.after(100, self.analyze_url) 
                except:
                    pass
            time.sleep(1)  # Sleep to save system resources

    def check_virustotal(self, url):
        """Check the domain against VirusTotal API"""
        domain = url.replace('https://','').replace('http://','').split('/')[0].split('?')[0]
        vt_url = f"https://www.virustotal.com/api/v3/domains/{domain}"
        headers = {"accept": "application/json", "x-apikey": VT_API_KEY}
        try:
            response = requests.get(vt_url, headers=headers, timeout=10)
            if response.status_code == 200:
                stats = response.json()['data']['attributes']['last_analysis_stats']
                return stats, True
            return None, False
        except: 
            return None, False

    def analyze_url(self):
        url = self.url_entry.get().strip()
        if not url: return

        self.status_label.configure(text="Analyzing Copied Link... ⚡", text_color="white")
        self.update()

        # Perform Scan
        vt_stats, vt_success = self.check_virustotal(url)
        
        final_report = "=== [ Smart Scan Report ] ===\n\n"
        is_threat = False

        if vt_success:
            final_report += f"🚩 Global Threats Detected: {vt_stats['malicious']}\n"
            final_report += f"✅ Clean/Harmless Ratings: {vt_stats['harmless']}\n"
            if vt_stats['malicious'] > 0: 
                is_threat = True
        
        # Heuristic check for deceptive characters
        if "@" in url:
            final_report += "\n⚠️ WARNING: Deceptive '@' symbol detected in the URL!"
            is_threat = True

        # Determine Final Status
        status = "DANGER! Do not open ❌" if is_threat else "URL seems safe to use ✅"
        color = "#ff4d4d" if is_threat else "#2ecc71"

        # Update UI
        self.status_label.configure(text=status, text_color=color)
        self.details_box.configure(state="normal")
        self.details_box.delete("0.0", "end")
        self.details_box.insert("0.0", final_report)
        self.details_box.configure(state="disabled")

if __name__ == "__main__":
    app = URLScannerApp()
    app.mainloop()
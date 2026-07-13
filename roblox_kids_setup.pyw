import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import shutil
from PIL import Image, ImageTk
import threading
import time

class RobloxKidsSetup:
    def __init__(self, root):
        self.root = root
        self.root.title("Roblox Kids Setup")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (600 // 2)
        y = (self.root.winfo_screenheight() // 2) - (500 // 2)
        self.root.geometry(f"+{x}+{y}")
        
        # Configure style
        self.setup_styles()
        
        # Variables
        self.current_screen = 0
        self.selected_language = tk.StringVar(value="en")
        self.install_path = tk.StringVar(value=r"C:\Program Files (x86)\RobloxKids")
        self.progress_value = tk.IntVar(value=0)
        
        # Language options
        self.languages = {
            "en": "English",
            "es": "Español (Spanish)",
            "fr": "Français (French)",
            "de": "Deutsch (German)",
            "ja": "日本語 (Japanese)"
        }
        
        # Create main container
        self.main_frame = tk.Frame(root, bg="#0052CC")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create screens
        self.screens = [
            self.create_welcome_screen,
            self.create_language_screen,
            self.create_location_screen,
            self.create_installing_screen,
            self.create_complete_screen
        ]
        
        # Show first screen
        self.show_screen(0)
    
    def setup_styles(self):
        """Configure colors and styles"""
        self.bg_color = "#0052CC"  # Roblox blue
        self.fg_color = "white"
        self.accent_color = "#004AA3"
    
    def create_header(self, parent):
        """Create header with logo and title"""
        header = tk.Frame(parent, bg=self.bg_color, height=100)
        header.pack(fill=tk.X, padx=0, pady=0)
        
        # Title
        title_label = tk.Label(
            header,
            text="Roblox Kids Setup",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        title_label.pack(pady=20)
        
        return header
    
    def create_progress_bar(self, parent, progress):
        """Create progress bar"""
        progress_frame = tk.Frame(parent, bg="white", height=10)
        progress_frame.pack(fill=tk.X, padx=20, pady=10)
        
        bar = tk.Canvas(progress_frame, bg="#E0E0E0", height=8, highlightthickness=0)
        bar.pack(fill=tk.X)
        
        bar_fill = tk.Canvas(bar, bg="#00AA00", height=8, highlightthickness=0)
        bar_fill.create_rectangle(0, 0, progress * 500, 8, fill="#00AA00", outline="")
        bar_fill.pack(fill=tk.X)
        
        return bar_fill
    
    def create_welcome_screen(self, parent):
        """Screen 1: Welcome"""
        content = tk.Frame(parent, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        subtitle = tk.Label(
            content,
            text="Welcome to Roblox Kids Setup",
            font=("Arial", 14, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle.pack(pady=10)
        
        # Progress
        progress_frame = tk.Frame(content, bg="#E0E0E0", height=6)
        progress_frame.pack(fill=tk.X, pady=20)
        bar = tk.Canvas(progress_frame, bg="#00AA00", height=6, highlightthickness=0)
        bar.create_rectangle(0, 0, 100, 6, fill="#00AA00", outline="")
        bar.pack(fill=tk.X)
        
        # Message
        msg = tk.Label(
            content,
            text="This is so cool game\nNo blood • No virus",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.fg_color,
            justify=tk.CENTER
        )
        msg.pack(pady=40, expand=True)
        
        # Buttons
        button_frame = tk.Frame(content, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=20)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=self.on_cancel,
            width=10,
            bg="#888888",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Next >",
            command=lambda: self.show_screen(1),
            width=10,
            bg="#0077CC",
            fg="white"
        ).pack(side=tk.RIGHT, padx=5)
        
        return content
    
    def create_language_screen(self, parent):
        """Screen 2: Language Selection"""
        content = tk.Frame(parent, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        title = tk.Label(
            content,
            text="Language",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        title.pack(pady=10)
        
        subtitle = tk.Label(
            content,
            text="Select the language you wish Roblox Kids to use",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle.pack(pady=5)
        
        # Progress
        progress_frame = tk.Frame(content, bg="#E0E0E0", height=6)
        progress_frame.pack(fill=tk.X, pady=20)
        bar = tk.Canvas(progress_frame, bg="#00AA00", height=6, highlightthickness=0)
        bar.create_rectangle(0, 0, 200, 6, fill="#00AA00", outline="")
        bar.pack(fill=tk.X)
        
        # Language options
        lang_frame = tk.Frame(content, bg=self.bg_color)
        lang_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        for lang_code, lang_name in self.languages.items():
            tk.Radiobutton(
                lang_frame,
                text=lang_name,
                variable=self.selected_language,
                value=lang_code,
                bg=self.bg_color,
                fg=self.fg_color,
                selectcolor="#004AA3",
                font=("Arial", 10)
            ).pack(anchor=tk.W, pady=5)
        
        # Buttons
        button_frame = tk.Frame(content, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=20)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=self.on_cancel,
            width=10,
            bg="#888888",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="< Back",
            command=lambda: self.show_screen(0),
            width=10,
            bg="#888888",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Next >",
            command=lambda: self.show_screen(2),
            width=10,
            bg="#0077CC",
            fg="white"
        ).pack(side=tk.RIGHT, padx=5)
        
        return content
    
    def create_location_screen(self, parent):
        """Screen 3: Install Location"""
        content = tk.Frame(parent, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        title = tk.Label(
            content,
            text="Choose Install Location",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        title.pack(pady=10)
        
        subtitle = tk.Label(
            content,
            text="Setup will install Roblox Kids in the following folder",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle.pack(pady=5)
        
        # Progress
        progress_frame = tk.Frame(content, bg="#E0E0E0", height=6)
        progress_frame.pack(fill=tk.X, pady=20)
        bar = tk.Canvas(progress_frame, bg="#00AA00", height=6, highlightthickness=0)
        bar.create_rectangle(0, 0, 300, 6, fill="#00AA00", outline="")
        bar.pack(fill=tk.X)
        
        # Destination folder
        folder_label = tk.Label(
            content,
            text="Destination Folder:",
            font=("Arial", 10, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        folder_label.pack(anchor=tk.W, pady=(20, 5))
        
        path_frame = tk.Frame(content, bg=self.bg_color)
        path_frame.pack(fill=tk.X, pady=5)
        
        path_entry = tk.Entry(path_frame, textvariable=self.install_path, width=40)
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        tk.Button(
            path_frame,
            text="Browse...",
            command=self.browse_folder,
            width=10
        ).pack(side=tk.LEFT)
        
        # Disk space info
        space_frame = tk.Frame(content, bg=self.bg_color)
        space_frame.pack(fill=tk.X, pady=20)
        
        tk.Label(
            space_frame,
            text="Space required: 446.5 MB",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        ).pack(anchor=tk.W, pady=5)
        
        tk.Label(
            space_frame,
            text="Space available: 49.3 GB",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        ).pack(anchor=tk.W, pady=5)
        
        # Buttons
        button_frame = tk.Frame(content, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=20)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=self.on_cancel,
            width=10,
            bg="#888888",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="< Back",
            command=lambda: self.show_screen(1),
            width=10,
            bg="#888888",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Install",
            command=lambda: self.show_screen(3),
            width=10,
            bg="#00AA00",
            fg="white"
        ).pack(side=tk.RIGHT, padx=5)
        
        return content
    
    def create_installing_screen(self, parent):
        """Screen 4: Installing"""
        content = tk.Frame(parent, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        title = tk.Label(
            content,
            text="Installing",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        title.pack(pady=10)
        
        subtitle = tk.Label(
            content,
            text="Please wait while Roblox Kids is being installed",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle.pack(pady=5)
        
        # Progress
        progress_label = tk.Label(
            content,
            text="0%",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        progress_label.pack(pady=10)
        
        progress_frame = tk.Frame(content, bg="#E0E0E0", height=10)
        progress_frame.pack(fill=tk.X, pady=20)
        
        self.progress_bar = tk.Canvas(progress_frame, bg="#00AA00", height=10, highlightthickness=0)
        self.progress_bar.pack(fill=tk.X)
        
        # Install details
        details_label = tk.Label(
            content,
            text="Create shortcut: C:\\Users\\...\\Desktop\\Roblox Kids",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        details_label.pack(pady=20, expand=True)
        
        tk.Button(
            content,
            text="Show details",
            width=15
        ).pack(pady=10)
        
        # Start installation in background
        self.root.after(500, self.simulate_installation)
        
        return content
    
    def create_complete_screen(self, parent):
        """Screen 5: Completion"""
        content = tk.Frame(parent, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        title = tk.Label(
            content,
            text="Completing Roblox Kids Setup",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        title.pack(pady=10)
        
        subtitle = tk.Label(
            content,
            text="Roblox Kids has been installed on your computer",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle.pack(pady=5)
        
        # Progress (100%)
        progress_frame = tk.Frame(content, bg="#E0E0E0", height=6)
        progress_frame.pack(fill=tk.X, pady=20)
        bar = tk.Canvas(progress_frame, bg="#00AA00", height=6, highlightthickness=0)
        bar.create_rectangle(0, 0, 500, 6, fill="#00AA00", outline="")
        bar.pack(fill=tk.X)
        
        # Completion message
        msg = tk.Label(
            content,
            text="✓ Installation Complete!\n\nClick Finish to close the Setup",
            font=("Arial", 12),
            bg=self.bg_color,
            fg=self.fg_color,
            justify=tk.CENTER
        )
        msg.pack(pady=40, expand=True)
        
        # Checkbox
        tk.Checkbutton(
            content,
            text="Run Roblox Kids",
            bg=self.bg_color,
            fg=self.fg_color,
            selectcolor="#004AA3"
        ).pack(anchor=tk.W, pady=10)
        
        # Buttons
        button_frame = tk.Frame(content, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=20)
        
        tk.Button(
            button_frame,
            text="Finish",
            command=self.on_finish,
            width=10,
            bg="#00AA00",
            fg="white"
        ).pack(side=tk.RIGHT, padx=5)
        
        return content
    
    def show_screen(self, screen_num):
        """Display a specific screen"""
        # Clear current screen
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        
        # Create header
        self.create_header(self.main_frame)
        
        # Create content area
        content_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Call screen creation function
        self.screens[screen_num](content_frame)
        
        self.current_screen = screen_num
    
    def browse_folder(self):
        """Browse for installation folder"""
        folder = filedialog.askdirectory(title="Select Installation Folder")
        if folder:
            self.install_path.set(folder)
    
    def simulate_installation(self):
        """Simulate installation progress"""
        if self.current_screen == 3:
            current = self.progress_value.get()
            if current < 100:
                self.progress_value.set(current + 5)
                width = (current + 5) * 5
                self.progress_bar.create_rectangle(0, 0, width, 10, fill="#00AA00", outline="")
                self.root.after(200, self.simulate_installation)
            else:
                self.root.after(1000, lambda: self.show_screen(4))
    
    def on_cancel(self):
        """Handle cancel button"""
        if messagebox.askyesno("Cancel Setup", "Are you sure you want to cancel the installation?"):
            self.root.destroy()
    
    def on_finish(self):
        """Handle finish button"""
        messagebox.showinfo("Setup Complete", "Roblox Kids has been successfully installed!")
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = RobloxKidsSetup(root)
    root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os

from models.resume import ResumeModel
from utils.theme import ThemeManager
from utils.json_manager import JSONManager
from utils.constants import (
    APP_NAME, WINDOW_WIDTH, WINDOW_HEIGHT, SPLASH_DELAY_MS, 
    AUTOSAVE_INTERVAL_MS, DEFAULT_PDF_EXPORT, DEFAULT_TXT_EXPORT
)

# UI Components (To be implemented in subsequent steps)
from ui.header import HeaderFrame
from ui.personal_tab import PersonalTab
from ui.education_tab import EducationTab
from ui.experience_tab import ExperienceTab
from ui.projects_tab import ProjectsTab
from ui.skills_tab import SkillsTab
from ui.cover_letter_tab import CoverLetterTab
from ui.preview_tab import PreviewTab

class ResumeApp:
    """Main application class for Pro-Resume-Builder."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.withdraw() # Hide main window during splash screen
        
        # State Management
        self.json_manager = JSONManager()
        self.resume_model = ResumeModel()
        self.resume_model, self.config = self.json_manager.load()
        
        # Ensure default config exists
        self._initialize_config()
        
        # Theme Management
        self.theme_manager = ThemeManager(self.root, self.config.get("theme", "light"))
        self.theme_manager.set_font(self.config["font"], 10)
        self.theme_manager.set_primary_color(self.config["color"])
        
        self.show_splash_screen()

    def _initialize_config(self):
        """Sets default configuration values if they don't exist."""
        defaults = {
            "theme": "light",
            "font": "Arial",
            "color": "#3B82F6",
            "template": "Classic",
            "watermark": True
        }
        for key, val in defaults.items():
            if key not in self.config:
                self.config[key] = val

    def show_splash_screen(self):
        """Displays a splash screen while the app 'loads'."""
        self.splash = tk.Toplevel(self.root)
        self.splash.overrideredirect(True)
        
        # Center splash screen
        splash_width = 400
        splash_height = 250
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (splash_width // 2)
        y = (screen_height // 2) - (splash_height // 2)
        self.splash.geometry(f"{splash_width}x{splash_height}+{x}+{y}")
        
        self.splash.configure(bg=self.theme_manager.colors["highlight"])
        
        tk.Label(
            self.splash,
            text=APP_NAME,
            font=("Helvetica", 24, "bold"),
            bg=self.theme_manager.colors["highlight"],
            fg="#FFFFFF"
        ).pack(expand=False)

        tk.Label(
            self.splash,
            text="By Kesar Kaushik",
            font=("Helvetica", 14, "bold"),
            bg=self.theme_manager.colors["highlight"],
            fg="#FFFFFF"
        ).pack(expand=False, pady=(5, 0))

        
        # Progress bar for visual effect
        self.progress = ttk.Progressbar(self.splash, orient="horizontal", length=300, mode="determinate")
        self.progress.pack(pady=20)
        self.update_progress(0)

    def update_progress(self, value):
        """Animates the progress bar on the splash screen."""
        if value <= 100:
            self.progress["value"] = value
            self.splash.update_idletasks()
            self.root.after(int(SPLASH_DELAY_MS / 10), self.update_progress, value + 10)
        else:
            self.splash.destroy()
            self.setup_main_window()

    def setup_main_window(self):
        """Configures and displays the main application window."""
        self.root.deiconify()
        self.root.title(f"{APP_NAME} - Professional Resume Generator")
        
        # Center main window
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (WINDOW_WIDTH // 2)
        y = (screen_height // 2) - (WINDOW_HEIGHT // 2)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")
        self.root.minsize(800, 600)
        
        self.create_menu()
        self.bind_shortcuts()
        self.build_ui()
        self.start_autosave()

    def create_menu(self):
        """Builds the top menu bar."""
        menubar = tk.Menu(self.root)
        
        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Save", command=self.save_data, accelerator="Ctrl+S")
        file_menu.add_separator()
        file_menu.add_command(label="Export PDF", command=self.export_pdf, accelerator="Ctrl+E")
        file_menu.add_command(label="Export Text", command=self.export_text)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_closing, accelerator="Ctrl+Q")
        menubar.add_cascade(label="File", menu=file_menu)
        
        # View Menu
        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="Toggle Theme", command=self.toggle_theme, accelerator="Ctrl+T")
        menubar.add_cascade(label="View", menu=view_menu)
        
        self.root.config(menu=menubar)

    def bind_shortcuts(self):
        """Binds keyboard shortcuts to application functions."""
        self.root.bind("<Control-s>", lambda e: self.save_data())
        self.root.bind("<Control-e>", lambda e: self.export_pdf())
        self.root.bind("<Control-q>", lambda e: self.on_closing())
        self.root.bind("<Control-t>", lambda e: self.toggle_theme())
        # Handle window close button
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def build_ui(self):
        """Constructs the main UI layout."""
        self.main_container = ttk.Frame(self.root, padding="10")
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Header (Contains Global Configs like Fonts, Colors, Templates)
        self.header = HeaderFrame(self.main_container, self.config, self.theme_manager, self.trigger_preview_update)
        self.header.pack(fill=tk.X, pady=(0, 10))
        
        # Main Content Notebook (Tabs)
        self.notebook = ttk.Notebook(self.main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Footer / status area (always visible)
        self.footer = ttk.Frame(self.main_container, style="Card.TFrame")
        self.footer.pack(fill=tk.X, side=tk.BOTTOM, pady=(10, 0))
        ttk.Label(
            self.footer,
            text="Made with  Developed by Kesar Kaushik",

            style="Card.TLabel"
        ).pack(fill=tk.X)

        

        
        # Initialize Tabs
        self.tabs = {
            "Personal": PersonalTab(self.notebook, self.resume_model.personal, self.theme_manager),
            "Education": EducationTab(self.notebook, self.resume_model.education, self.theme_manager),
            "Experience": ExperienceTab(self.notebook, self.resume_model.experience, self.theme_manager),
            "Projects": ProjectsTab(self.notebook, self.resume_model.projects, self.theme_manager),
            "Skills": SkillsTab(self.notebook, self.resume_model.skills, self.theme_manager),
            "Cover Letter": CoverLetterTab(self.notebook, self.resume_model.personal, self.resume_model.cover_letter, self.theme_manager),
            "Preview": PreviewTab(self.notebook, self.resume_model, self.config, self.theme_manager)
        }
        # Ensure single initialization (do not overwrite existing tabs)
        for name, tab in self.tabs.items():
            self.notebook.add(tab.frame, text=name)
            
        # Bind tab change event to update preview automatically
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

    def on_tab_changed(self, event):
        """Triggered when user switches tabs. Updates preview if Preview tab is selected."""
        current_tab = self.notebook.tab(self.notebook.select(), "text")
        if current_tab == "Preview":
            self.trigger_preview_update()

    def trigger_preview_update(self):
        """Forces the Preview tab to re-render based on current models and config."""
        # Ensure config is updated from header
        self.config.update(self.header.get_current_config())
        self.tabs["Preview"].refresh_preview()

    def toggle_theme(self):
        """Toggles Dark/Light mode and updates the config."""
        self.theme_manager.toggle_theme()
        self.config["theme"] = self.theme_manager.current_theme
        self.trigger_preview_update()

    def save_data(self):
        """Forces a manual save of the current data state."""
        self.config.update(self.header.get_current_config())
        if self.json_manager.save(self.resume_model, self.config):
            messagebox.showinfo("Success", "Resume data saved successfully!", parent=self.root)
        else:
            messagebox.showerror("Error", "Failed to save data.", parent=self.root)

    def start_autosave(self):
        """Initializes the periodic auto-save loop."""
        self.config.update(self.header.get_current_config())
        self.json_manager.auto_save(self.resume_model, self.config)
        self.root.after(AUTOSAVE_INTERVAL_MS, self.start_autosave)

    def export_pdf(self):
        """Triggers the PDF Generator."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".pdf", 
            initialfile="My_Resume.pdf",
            title="Export Resume as PDF",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if filepath:
            try:
                self.config.update(self.header.get_current_config())
                # Pass to preview tab's generator method or instantiate here
                self.tabs["Preview"].generate_pdf_export(filepath)
                messagebox.showinfo("Success", f"PDF exported successfully to\n{filepath}", parent=self.root)
            except Exception as e:
                messagebox.showerror("Export Error", f"An error occurred:\n{str(e)}", parent=self.root)

    def export_text(self):
        """Triggers the Text Generator."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt", 
            initialfile="My_Resume.txt",
            title="Export Resume as Text",
            filetypes=[("Text Files", "*.txt")]
        )
        if filepath:
            try:
                from generators.text_generator import ResumeTextGenerator
                self.config.update(self.header.get_current_config())
                generator = ResumeTextGenerator(self.resume_model, self.config)
                generator.generate(filepath)
                messagebox.showinfo("Success", f"Text file exported successfully to\n{filepath}", parent=self.root)
            except Exception as e:
                messagebox.showerror("Export Error", f"An error occurred:\n{str(e)}", parent=self.root)

    def on_closing(self):
        """Handles application shutdown."""
        # Perform final save
        self.config.update(self.header.get_current_config())
        self.json_manager.save(self.resume_model, self.config)
        self.root.destroy()
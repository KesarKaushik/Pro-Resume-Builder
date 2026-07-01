import tkinter as tk
from tkinter import ttk

class ThemeManager:
    """Manages the application's visual themes, colors, and fonts."""
    
    # Color palettes
    LIGHT_THEME = {
        "bg": "#F3F4F6",
        "fg": "#1F2937",
        "frame_bg": "#FFFFFF",
        "input_bg": "#FFFFFF",
        "input_fg": "#000000",
        "highlight": "#3B82F6",
        "border": "#E5E7EB",
        "error": "#EF4444",
        "success": "#10B981"
    }

    DARK_THEME = {
        "bg": "#111827",
        "fg": "#F9FAFB",
        "frame_bg": "#1F2937",
        "input_bg": "#374151",
        "input_fg": "#FFFFFF",
        "highlight": "#60A5FA",
        "border": "#4B5563",
        "error": "#F87171",
        "success": "#34D399"
    }

    def __init__(self, root: tk.Tk, default_theme="light"):
        self.root = root
        self.current_theme = default_theme
        self.colors = self.LIGHT_THEME if default_theme == "light" else self.DARK_THEME
        
        # Default typography
        self.font_family = "Helvetica"
        self.font_size = 10
        
        self.style = ttk.Style(self.root)
        
        # Use 'clam' as a base theme as it is highly customizable across platforms
        if "clam" in self.style.theme_names():
            self.style.theme_use("clam")
            
        self.apply_theme()

    def toggle_theme(self):
        """Switches between dark and light themes."""
        self.current_theme = "dark" if self.current_theme == "light" else "light"
        self.colors = self.LIGHT_THEME if self.current_theme == "light" else self.DARK_THEME
        self.apply_theme()

    def set_font(self, family: str, size: int):
        """Updates the global application font."""
        self.font_family = family
        self.font_size = size
        self.apply_theme()

    def set_primary_color(self, hex_color: str):
        """Updates the primary highlight color dynamically."""
        self.colors["highlight"] = hex_color
        self.apply_theme()

    def apply_theme(self):
        """Applies the current color palette and font settings to the application UI widgets."""
        bg = self.colors["bg"]
        fg = self.colors["fg"]
        frame_bg = self.colors["frame_bg"]
        input_bg = self.colors["input_bg"]
        input_fg = self.colors["input_fg"]
        highlight = self.colors["highlight"]
        
        self.root.configure(bg=bg)
        
        # Core application fonts
        default_font = (self.font_family, self.font_size)
        h1_font = (self.font_family, int(self.font_size * 1.5), "bold")
        h2_font = (self.font_family, int(self.font_size * 1.25), "bold")

        # General Frames
        self.style.configure("TFrame", background=bg)
        self.style.configure("Card.TFrame", background=frame_bg, relief="flat")
        
        # Labels
        self.style.configure("TLabel", background=bg, foreground=fg, font=default_font)
        self.style.configure("Card.TLabel", background=frame_bg, foreground=fg, font=default_font)
        self.style.configure("Header.TLabel", background=bg, foreground=highlight, font=h1_font)
        self.style.configure("Subheader.TLabel", background=bg, foreground=fg, font=h2_font)
        
        # Buttons
        self.style.configure(
            "TButton", 
            background=highlight, 
            foreground="#FFFFFF", 
            font=(self.font_family, self.font_size, "bold"),
            borderwidth=0,
            padding=6
        )
        self.style.map(
            "TButton",
            background=[("active", self._adjust_color_brightness(highlight, 1.2)), ("disabled", self.colors["border"])]
        )

        # Outline/Secondary Buttons
        self.style.configure(
            "Outline.TButton",
            background=frame_bg,
            foreground=fg,
            borderwidth=1,
            bordercolor=self.colors["border"]
        )
        self.style.map(
            "Outline.TButton",
            background=[("active", self.colors["border"])]
        )
        
        # Entry / Combobox / Text
        self.style.configure(
            "TEntry", 
            fieldbackground=input_bg, 
            foreground=input_fg, 
            bordercolor=self.colors["border"],
            lightcolor=self.colors["border"],
            darkcolor=self.colors["border"],
            font=default_font
        )
        self.style.configure(
            "TCombobox", 
            fieldbackground=input_bg, 
            foreground=input_fg, 
            background=input_bg,
            font=default_font
        )

        # Notebook (Tabs)
        self.style.configure(
            "TNotebook", 
            background=bg, 
            borderwidth=0
        )
        self.style.configure(
            "TNotebook.Tab", 
            background=frame_bg, 
            foreground=fg, 
            padding=[10, 5], 
            font=default_font,
            borderwidth=0
        )
        self.style.map(
            "TNotebook.Tab",
            background=[("selected", highlight)],
            foreground=[("selected", "#FFFFFF")]
        )

        # Scrollbar
        self.style.configure(
            "Vertical.TScrollbar",
            background=frame_bg,
            troughcolor=bg,
            bordercolor=bg,
            arrowcolor=fg
        )

        # Progressbar
        self.style.configure(
            "Horizontal.TProgressbar",
            troughcolor=frame_bg,
            background=highlight,
            thickness=10
        )

    def _adjust_color_brightness(self, hex_color: str, factor: float) -> str:
        """Utility to lighten or darken a hex color for hover states."""
        hex_color = hex_color.lstrip('#')
        if len(hex_color) != 6:
            return f"#{hex_color}"
        
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        r = min(255, max(0, int(r * factor)))
        g = min(255, max(0, int(g * factor)))
        b = min(255, max(0, int(b * factor)))
        
        return f"#{r:02x}{g:02x}{b:02x}"
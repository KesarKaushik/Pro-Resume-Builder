import tkinter as tk
from tkinter import ttk
from utils.constants import FONT_OPTIONS, TEMPLATE_OPTIONS, COLOR_OPTIONS

class HeaderFrame(ttk.Frame):
    """
    Top-level toolbar/header for global resume configurations like 
    Fonts, Color Palettes, and Layout Templates.
    """
    
    def __init__(self, parent, config, theme_manager, update_callback):
        super().__init__(parent, style="Card.TFrame")
        
        self.config = config
        self.theme_manager = theme_manager
        self.update_callback = update_callback
        
        # StringVars for UI bindings
        self.font_var = tk.StringVar(value=self.config.get("font", FONT_OPTIONS[0]))
        self.template_var = tk.StringVar(value=self.config.get("template", TEMPLATE_OPTIONS[0]))
        
        # Color var holds the hex, but we display the name in the UI
        current_hex = self.config.get("color", COLOR_OPTIONS["Navy Blue"])
        current_color_name = "Navy Blue"
        for name, hex_val in COLOR_OPTIONS.items():
            if hex_val.lower() == current_hex.lower():
                current_color_name = name
                break
        self.color_var = tk.StringVar(value=current_color_name)

        self._build_ui()

    def _build_ui(self):
        """Constructs the toolbar layout."""
        # Main container with padding
        container = ttk.Frame(self, style="Card.TFrame")
        container.pack(fill=tk.X, padx=15, pady=10)
        
        # App Title / Brand
        title_label = ttk.Label(container, text="Pro-Resume-Builder", style="Header.TLabel")
        title_label.pack(side=tk.LEFT, padx=(0, 30))
        
        # Configuration Controls
        controls_frame = ttk.Frame(container, style="Card.TFrame")
        controls_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Font Selection
        ttk.Label(controls_frame, text="Font:", style="Card.TLabel").pack(side=tk.LEFT, padx=(10, 5))
        self.font_combo = ttk.Combobox(
            controls_frame, 
            textvariable=self.font_var, 
            values=FONT_OPTIONS, 
            state="readonly",
            width=12
        )
        self.font_combo.pack(side=tk.LEFT)
        self.font_combo.bind("<<ComboboxSelected>>", self._on_config_change)
        
        # Color Selection
        ttk.Label(controls_frame, text="Color Theme:", style="Card.TLabel").pack(side=tk.LEFT, padx=(20, 5))
        self.color_combo = ttk.Combobox(
            controls_frame, 
            textvariable=self.color_var, 
            values=list(COLOR_OPTIONS.keys()), 
            state="readonly",
            width=15
        )
        self.color_combo.pack(side=tk.LEFT)
        self.color_combo.bind("<<ComboboxSelected>>", self._on_color_change)

        # Template Selection
        ttk.Label(controls_frame, text="Template:", style="Card.TLabel").pack(side=tk.LEFT, padx=(20, 5))
        self.template_combo = ttk.Combobox(
            controls_frame, 
            textvariable=self.template_var, 
            values=TEMPLATE_OPTIONS, 
            state="readonly",
            width=12
        )
        self.template_combo.pack(side=tk.LEFT)
        self.template_combo.bind("<<ComboboxSelected>>", self._on_config_change)

    def _on_color_change(self, event=None):
        """Handles theme color updates."""
        selected_name = self.color_var.get()
        hex_color = COLOR_OPTIONS.get(selected_name, "#000000")
        
        # Update theme manager so the UI buttons reflect the new color
        self.theme_manager.set_primary_color(hex_color)
        
        # Trigger the downstream update for the preview
        self._on_config_change()

    def _on_config_change(self, event=None):
        """Triggers the callback when any global setting is modified."""
        # Update UI font globally
        self.theme_manager.set_font(self.font_var.get(), self.theme_manager.font_size)
        
        if self.update_callback:
            self.update_callback()

    def get_current_config(self) -> dict:
        """Returns the current state of the header configuration."""
        selected_color_name = self.color_var.get()
        hex_color = COLOR_OPTIONS.get(selected_color_name, "#000000")
        
        return {
            "font": self.font_var.get(),
            "color": hex_color,
            "template": self.template_var.get()
        }
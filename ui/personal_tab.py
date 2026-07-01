import tkinter as tk
from tkinter import ttk, filedialog
import os

class PersonalTab:
    """UI Tab for managing personal and contact information."""
    
    def __init__(self, parent_notebook, model, theme_manager):
        self.model = model
        self.theme_manager = theme_manager
        
        self.frame = ttk.Frame(parent_notebook, padding="20")
        
        # StringVars for two-way data binding
        self.first_name_var = tk.StringVar(value=self.model.first_name)
        self.last_name_var = tk.StringVar(value=self.model.last_name)
        self.email_var = tk.StringVar(value=self.model.email)
        self.phone_var = tk.StringVar(value=self.model.phone)
        self.location_var = tk.StringVar(value=self.model.location)
        self.linkedin_var = tk.StringVar(value=self.model.linkedin)
        self.photo_path_var = tk.StringVar(value=self.model.photo_path)

        # Bind variables to update the model dynamically
        self._setup_traces()
        self._build_ui()

    def _setup_traces(self):
        """Attaches traces to update the model when the user types."""
        self.first_name_var.trace_add("write", lambda *args: setattr(self.model, 'first_name', self.first_name_var.get()))
        self.last_name_var.trace_add("write", lambda *args: setattr(self.model, 'last_name', self.last_name_var.get()))
        self.email_var.trace_add("write", lambda *args: setattr(self.model, 'email', self.email_var.get()))
        self.phone_var.trace_add("write", lambda *args: setattr(self.model, 'phone', self.phone_var.get()))
        self.location_var.trace_add("write", lambda *args: setattr(self.model, 'location', self.location_var.get()))
        self.linkedin_var.trace_add("write", lambda *args: setattr(self.model, 'linkedin', self.linkedin_var.get()))
        self.photo_path_var.trace_add("write", lambda *args: setattr(self.model, 'photo_path', self.photo_path_var.get()))

    def _build_ui(self):
        """Constructs the form layout."""
        # Main content card
        card = ttk.Frame(self.frame, style="Card.TFrame", padding="20")
        card.pack(fill=tk.BOTH, expand=True)

        ttk.Label(card, text="Personal Details", style="Subheader.TLabel").grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))

        # First Name
        ttk.Label(card, text="First Name:", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(card, textvariable=self.first_name_var, width=40).grid(row=1, column=1, sticky=tk.W, pady=5, padx=5)

        # Last Name
        ttk.Label(card, text="Last Name:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(card, textvariable=self.last_name_var, width=40).grid(row=2, column=1, sticky=tk.W, pady=5, padx=5)

        # Email
        ttk.Label(card, text="Email Address:", style="Card.TLabel").grid(row=3, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(card, textvariable=self.email_var, width=40).grid(row=3, column=1, sticky=tk.W, pady=5, padx=5)

        # Phone
        ttk.Label(card, text="Phone Number:", style="Card.TLabel").grid(row=4, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(card, textvariable=self.phone_var, width=40).grid(row=4, column=1, sticky=tk.W, pady=5, padx=5)

        # Location
        ttk.Label(card, text="Location (City, State):", style="Card.TLabel").grid(row=5, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(card, textvariable=self.location_var, width=40).grid(row=5, column=1, sticky=tk.W, pady=5, padx=5)

        # LinkedIn
        ttk.Label(card, text="LinkedIn URL:", style="Card.TLabel").grid(row=6, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(card, textvariable=self.linkedin_var, width=40).grid(row=6, column=1, sticky=tk.W, pady=5, padx=5)

        # Divider
        ttk.Separator(card, orient='horizontal').grid(row=7, column=0, columnspan=2, sticky="ew", pady=20)

        # Profile Photo Section
        ttk.Label(card, text="Profile Photo", style="Subheader.TLabel").grid(row=8, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        photo_frame = ttk.Frame(card, style="Card.TFrame")
        photo_frame.grid(row=9, column=0, columnspan=2, sticky=tk.W, padx=5)
        
        self.photo_label = ttk.Label(photo_frame, text="No photo selected" if not self.model.photo_path else os.path.basename(self.model.photo_path), style="Card.TLabel")
        self.photo_label.pack(side=tk.LEFT, padx=(0, 15))
        
        ttk.Button(photo_frame, text="Browse...", command=self._browse_photo, style="Outline.TButton").pack(side=tk.LEFT)
        ttk.Button(photo_frame, text="Clear", command=self._clear_photo, style="Outline.TButton").pack(side=tk.LEFT, padx=5)

        # Note about photo editor
        ttk.Label(card, text="* Advanced cropping and filters available in the Preview Tab", style="Card.TLabel", foreground="gray").grid(row=10, column=0, columnspan=2, sticky=tk.W, pady=(10, 0), padx=5)

    def _browse_photo(self):
        """Opens a file dialog to select a profile photo."""
        filepath = filedialog.askopenfilename(
            title="Select Profile Photo",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if filepath:
            self.photo_path_var.set(filepath)
            self.photo_label.config(text=os.path.basename(filepath))

    def _clear_photo(self):
        """Clears the currently selected profile photo."""
        self.photo_path_var.set("")
        self.photo_label.config(text="No photo selected")
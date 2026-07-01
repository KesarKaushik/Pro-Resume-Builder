import tkinter as tk
from tkinter import ttk

class CoverLetterTab:
    """UI Tab for drafting a professional cover letter."""
    
    def __init__(self, parent_notebook, personal_model, cover_letter_model, theme_manager):
        self.personal_model = personal_model
        self.model = cover_letter_model
        self.theme_manager = theme_manager
        
        self.frame = ttk.Frame(parent_notebook, padding="20")
        
        self._build_ui()

    def _build_ui(self):
        """Constructs the cover letter form layout."""
        # Main container with a scrollable canvas if needed, but a simple grid works well here
        card = ttk.Frame(self.frame, style="Card.TFrame", padding="20")
        card.pack(fill=tk.BOTH, expand=True)

        ttk.Label(card, text="Cover Letter Details", style="Subheader.TLabel").grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # Info Note
        note_text = "* Your personal contact information (Name, Email, Phone) will be automatically added to the header."
        ttk.Label(card, text=note_text, font=(self.theme_manager.font_family, int(self.theme_manager.font_size * 0.9), "italic"), foreground="gray", background=self.theme_manager.colors["frame_bg"]).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(0, 15))

        # Date
        ttk.Label(card, text="Date:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
        self.date_var = tk.StringVar(value=self.model.date)
        self.date_var.trace_add("write", lambda *args: setattr(self.model, 'date', self.date_var.get()))
        ttk.Entry(card, textvariable=self.date_var, width=40).grid(row=2, column=1, sticky=tk.W, pady=5, padx=5)

        # Hiring Manager
        ttk.Label(card, text="Hiring Manager Name:", style="Card.TLabel").grid(row=3, column=0, sticky=tk.W, pady=5, padx=5)
        self.manager_var = tk.StringVar(value=self.model.hiring_manager)
        self.manager_var.trace_add("write", lambda *args: setattr(self.model, 'hiring_manager', self.manager_var.get()))
        ttk.Entry(card, textvariable=self.manager_var, width=40).grid(row=3, column=1, sticky=tk.W, pady=5, padx=5)

        # Company Name
        ttk.Label(card, text="Company Name:", style="Card.TLabel").grid(row=4, column=0, sticky=tk.W, pady=5, padx=5)
        self.company_var = tk.StringVar(value=self.model.company_name)
        self.company_var.trace_add("write", lambda *args: setattr(self.model, 'company_name', self.company_var.get()))
        ttk.Entry(card, textvariable=self.company_var, width=40).grid(row=4, column=1, sticky=tk.W, pady=5, padx=5)

        # Company Address
        ttk.Label(card, text="Company Address:", style="Card.TLabel").grid(row=5, column=0, sticky=tk.NW, pady=5, padx=5)
        self.address_text = tk.Text(card, height=3, width=50, font=(self.theme_manager.font_family, self.theme_manager.font_size), bg=self.theme_manager.colors["input_bg"], fg=self.theme_manager.colors["input_fg"], insertbackground=self.theme_manager.colors["input_fg"])
        self.address_text.grid(row=5, column=1, sticky=tk.W, pady=5, padx=5)
        
        if self.model.company_address:
            self.address_text.insert(tk.END, self.model.company_address)
        self.address_text.bind("<KeyRelease>", lambda e: setattr(self.model, 'company_address', self.address_text.get("1.0", tk.END).strip()))

        # Body
        ttk.Label(card, text="Letter Body:", style="Card.TLabel").grid(row=6, column=0, sticky=tk.NW, pady=(15, 5), padx=5)
        
        # Configure body text area to expand and fill available space
        card.rowconfigure(6, weight=1)
        card.columnconfigure(1, weight=1)
        
        self.body_text = tk.Text(card, font=(self.theme_manager.font_family, self.theme_manager.font_size), bg=self.theme_manager.colors["input_bg"], fg=self.theme_manager.colors["input_fg"], insertbackground=self.theme_manager.colors["input_fg"], wrap=tk.WORD)
        self.body_text.grid(row=6, column=1, sticky="nsew", pady=(15, 5), padx=5)
        
        if self.model.body:
            self.body_text.insert(tk.END, self.model.body)
        self.body_text.bind("<KeyRelease>", lambda e: setattr(self.model, 'body', self.body_text.get("1.0", tk.END).strip()))
        
        # Add a scrollbar to the body text
        scrollbar = ttk.Scrollbar(card, orient="vertical", command=self.body_text.yview)
        scrollbar.grid(row=6, column=2, sticky="ns", pady=(15, 5))
        self.body_text.configure(yscrollcommand=scrollbar.set)
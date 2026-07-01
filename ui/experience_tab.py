import tkinter as tk
from tkinter import ttk, messagebox
from models.experience import ExperienceInfo

class ExperienceTab:
    """UI Tab for managing professional experience entries."""
    
    def __init__(self, parent_notebook, model_list, theme_manager):
        self.model_list = model_list  # This is a list of ExperienceInfo objects
        self.theme_manager = theme_manager
        
        self.frame = ttk.Frame(parent_notebook)
        
        self._build_ui()
        self._load_existing_data()

    def _build_ui(self):
        """Constructs the layout with a scrollable area for multiple entries."""
        # Top Control Panel
        control_frame = ttk.Frame(self.frame, padding="10")
        control_frame.pack(fill=tk.X, side=tk.TOP)
        
        ttk.Label(control_frame, text="Professional Experience", style="Subheader.TLabel").pack(side=tk.LEFT)
        ttk.Button(control_frame, text="+ Add Experience", command=self._add_empty_entry).pack(side=tk.RIGHT)
        
        # Scrollable Area Setup
        self.canvas = tk.Canvas(self.frame, bg=self.theme_manager.colors["bg"], highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Enable Mousewheel scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _on_canvas_configure(self, event):
        """Ensures the scrollable frame expands to fill the canvas width."""
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        """Handles cross-platform mouse scrolling."""
        if str(self.canvas.focus_get()) == ".":
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _load_existing_data(self):
        """Populates the UI with existing experience data from the model."""
        for exp_item in self.model_list:
            self._create_entry_widget(exp_item)

    def _add_empty_entry(self):
        """Creates a new empty experience entry in both the model and UI."""
        new_exp = ExperienceInfo()
        self.model_list.append(new_exp)
        self._create_entry_widget(new_exp)
        # Scroll to bottom
        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def _create_entry_widget(self, exp_model):
        """Creates the form card for a single experience entry."""
        card = ttk.Frame(self.scrollable_frame, style="Card.TFrame", padding="15")
        card.pack(fill=tk.X, pady=(0, 15))
        
        # Save reference to the model object for deletion logic
        card.model_ref = exp_model 
        
        # Top row: Title and Controls
        header_frame = ttk.Frame(card, style="Card.TFrame")
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_lbl = ttk.Label(header_frame, text="Role Details", font=(self.theme_manager.font_family, self.theme_manager.font_size, "bold"), style="Card.TLabel")
        title_lbl.pack(side=tk.LEFT)
        
        ttk.Button(header_frame, text="Delete", style="Outline.TButton", command=lambda c=card: self._remove_entry(c)).pack(side=tk.RIGHT)
        
        # Form Fields Grid
        form_frame = ttk.Frame(card, style="Card.TFrame")
        form_frame.pack(fill=tk.X)
        form_frame.columnconfigure(1, weight=1)
        form_frame.columnconfigure(3, weight=1)

        # Variables bound to the model
        title_var = tk.StringVar(value=exp_model.job_title)
        company_var = tk.StringVar(value=exp_model.company)
        start_var = tk.StringVar(value=exp_model.start_date)
        end_var = tk.StringVar(value=exp_model.end_date)

        # Traces to auto-update model (for Entry widgets)
        title_var.trace_add("write", lambda *args: setattr(exp_model, 'job_title', title_var.get()))
        company_var.trace_add("write", lambda *args: setattr(exp_model, 'company', company_var.get()))
        start_var.trace_add("write", lambda *args: setattr(exp_model, 'start_date', start_var.get()))
        end_var.trace_add("write", lambda *args: setattr(exp_model, 'end_date', end_var.get()))

        # Job Title
        ttk.Label(form_frame, text="Job Title:", style="Card.TLabel").grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=title_var).grid(row=0, column=1, columnspan=3, sticky="ew", pady=5, padx=5)

        # Company
        ttk.Label(form_frame, text="Company/Org:", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=company_var).grid(row=1, column=1, columnspan=3, sticky="ew", pady=5, padx=5)

        # Dates
        ttk.Label(form_frame, text="Start Date:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=start_var).grid(row=2, column=1, sticky="ew", pady=5, padx=5)

        ttk.Label(form_frame, text="End Date:", style="Card.TLabel").grid(row=2, column=2, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=end_var).grid(row=2, column=3, sticky="ew", pady=5, padx=5)

        # Description (Text Widget)
        ttk.Label(form_frame, text="Responsibilities:", style="Card.TLabel").grid(row=3, column=0, sticky=tk.NW, pady=5, padx=5)
        
        desc_text = tk.Text(form_frame, height=4, font=(self.theme_manager.font_family, self.theme_manager.font_size), bg=self.theme_manager.colors["input_bg"], fg=self.theme_manager.colors["input_fg"], insertbackground=self.theme_manager.colors["input_fg"])
        desc_text.grid(row=3, column=1, columnspan=3, sticky="ew", pady=5, padx=5)
        
        # Insert initial data
        if exp_model.description:
            desc_text.insert(tk.END, exp_model.description)
            
        # Bind Text widget to update model on key release
        desc_text.bind("<KeyRelease>", lambda e, m=exp_model, t=desc_text: setattr(m, 'description', t.get("1.0", tk.END).strip()))

    def _remove_entry(self, card_widget):
        """Removes an experience entry from the UI and the underlying model."""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to remove this experience entry?"):
            model_to_remove = card_widget.model_ref
            if model_to_remove in self.model_list:
                self.model_list.remove(model_to_remove)
            
            card_widget.destroy()
            self.canvas.update_idletasks()
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))
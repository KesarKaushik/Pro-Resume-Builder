import tkinter as tk
from tkinter import ttk, messagebox
from models.education import EducationInfo

class EducationTab:
    """UI Tab for managing educational background entries."""
    
    def __init__(self, parent_notebook, model_list, theme_manager):
        self.model_list = model_list  # This is a list of EducationInfo objects
        self.theme_manager = theme_manager
        
        self.frame = ttk.Frame(parent_notebook)
        
        self._build_ui()
        self._load_existing_data()

    def _build_ui(self):
        """Constructs the layout with a scrollable area for multiple entries."""
        # Top Control Panel
        control_frame = ttk.Frame(self.frame, padding="10")
        control_frame.pack(fill=tk.X, side=tk.TOP)
        
        ttk.Label(control_frame, text="Education History", style="Subheader.TLabel").pack(side=tk.LEFT)
        ttk.Button(control_frame, text="+ Add Education", command=self._add_empty_entry).pack(side=tk.RIGHT)
        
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
        if str(self.canvas.focus_get()) == ".": # Basic check to prevent scrolling when focusing other widgets
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _load_existing_data(self):
        """Populates the UI with existing education data from the model."""
        for edu_item in self.model_list:
            self._create_entry_widget(edu_item)

    def _add_empty_entry(self):
        """Creates a new empty education entry in both the model and UI."""
        new_edu = EducationInfo()
        self.model_list.append(new_edu)
        self._create_entry_widget(new_edu)
        # Scroll to bottom
        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def _create_entry_widget(self, edu_model):
        """Creates the form card for a single education entry."""
        card = ttk.Frame(self.scrollable_frame, style="Card.TFrame", padding="15")
        card.pack(fill=tk.X, pady=(0, 15))
        
        # Save reference to the model object in the widget for deletion/reordering logic
        card.model_ref = edu_model 
        
        # Top row: Title and Controls
        header_frame = ttk.Frame(card, style="Card.TFrame")
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_lbl = ttk.Label(header_frame, text="Institution Details", font=(self.theme_manager.font_family, self.theme_manager.font_size, "bold"), style="Card.TLabel")
        title_lbl.pack(side=tk.LEFT)
        
        # Remove Button
        ttk.Button(header_frame, text="Delete", style="Outline.TButton", command=lambda c=card: self._remove_entry(c)).pack(side=tk.RIGHT)
        
        # Form Fields Grid
        form_frame = ttk.Frame(card, style="Card.TFrame")
        form_frame.pack(fill=tk.X)
        form_frame.columnconfigure(1, weight=1)
        form_frame.columnconfigure(3, weight=1)

        # Variables bound to the model
        degree_var = tk.StringVar(value=edu_model.degree)
        inst_var = tk.StringVar(value=edu_model.institution)
        start_var = tk.StringVar(value=edu_model.start_date)
        end_var = tk.StringVar(value=edu_model.end_date)
        grade_var = tk.StringVar(value=edu_model.grade)

        # Traces to auto-update model
        degree_var.trace_add("write", lambda *args: setattr(edu_model, 'degree', degree_var.get()))
        inst_var.trace_add("write", lambda *args: setattr(edu_model, 'institution', inst_var.get()))
        start_var.trace_add("write", lambda *args: setattr(edu_model, 'start_date', start_var.get()))
        end_var.trace_add("write", lambda *args: setattr(edu_model, 'end_date', end_var.get()))
        grade_var.trace_add("write", lambda *args: setattr(edu_model, 'grade', grade_var.get()))

        # Degree
        ttk.Label(form_frame, text="Degree/Major:", style="Card.TLabel").grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=degree_var).grid(row=0, column=1, columnspan=3, sticky="ew", pady=5, padx=5)

        # Institution
        ttk.Label(form_frame, text="School/University:", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=inst_var).grid(row=1, column=1, columnspan=3, sticky="ew", pady=5, padx=5)

        # Dates & Grade
        ttk.Label(form_frame, text="Start Year:", style="Card.TLabel").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=start_var).grid(row=2, column=1, sticky="ew", pady=5, padx=5)

        ttk.Label(form_frame, text="End Year:", style="Card.TLabel").grid(row=2, column=2, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=end_var).grid(row=2, column=3, sticky="ew", pady=5, padx=5)

        ttk.Label(form_frame, text="Grade/GPA:", style="Card.TLabel").grid(row=3, column=0, sticky=tk.W, pady=5, padx=5)
        ttk.Entry(form_frame, textvariable=grade_var).grid(row=3, column=1, sticky="ew", pady=5, padx=5)

    def _remove_entry(self, card_widget):
        """Removes an education entry from the UI and the underlying model."""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to remove this education entry?"):
            # Remove from model
            model_to_remove = card_widget.model_ref
            if model_to_remove in self.model_list:
                self.model_list.remove(model_to_remove)
            
            # Remove from UI
            card_widget.destroy()
            self.canvas.update_idletasks()
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))
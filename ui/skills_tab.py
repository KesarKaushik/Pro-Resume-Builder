import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from utils.constants import DEFAULT_SKILL_CATEGORIES

class SkillsTab:
    """UI Tab for managing categorized skills."""
    
    def __init__(self, parent_notebook, model, theme_manager):
        self.model = model  # SkillsInfo object
        if not hasattr(self.model, "categories"):
            self.model.categories = {}
        self.theme_manager = theme_manager
        
        self.frame = ttk.Frame(parent_notebook, padding="15")
        
        # Track currently selected category
        self.current_category = tk.StringVar()
        
        self._build_ui()
        self._load_categories()

    def _build_ui(self):
        """Constructs a two-pane layout: Categories on the left, Skills on the right."""
        # Split PanedWindow
        self.paned_window = ttk.PanedWindow(self.frame, orient=tk.HORIZONTAL)
        self.paned_window.pack(fill=tk.BOTH, expand=True)
        
        # --- Left Pane: Categories ---
        self.left_pane = ttk.Frame(self.paned_window, style="Card.TFrame", padding="10")
        self.paned_window.add(self.left_pane, weight=1)
        
        ttk.Label(self.left_pane, text="Skill Categories", style="Subheader.TLabel").pack(anchor=tk.W, pady=(0, 10))
        
        # Category Listbox
        self.cat_listbox = tk.Listbox(
            self.left_pane, 
            bg=self.theme_manager.colors["input_bg"],
            fg=self.theme_manager.colors["input_fg"],
            selectbackground=self.theme_manager.colors["highlight"],
            selectforeground="#FFFFFF",
            font=(self.theme_manager.font_family, self.theme_manager.font_size),
            relief="flat",
            highlightthickness=1,
            highlightcolor=self.theme_manager.colors["border"]
        )
        self.cat_listbox.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        self.cat_listbox.bind('<<ListboxSelect>>', self._on_category_select)
        
        # Add Category Controls
        cat_ctrl_frame = ttk.Frame(self.left_pane, style="Card.TFrame")
        cat_ctrl_frame.pack(fill=tk.X)
        
        self.new_cat_var = tk.StringVar()
        self.cat_combo = ttk.Combobox(cat_ctrl_frame, textvariable=self.new_cat_var, values=DEFAULT_SKILL_CATEGORIES)
        self.cat_combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        ttk.Button(cat_ctrl_frame, text="Add", command=self._add_category).pack(side=tk.RIGHT)
        ttk.Button(self.left_pane, text="Remove Selected Category", command=self._remove_category, style="Outline.TButton").pack(fill=tk.X, pady=(5, 0))

        # --- Right Pane: Skills ---
        self.right_pane = ttk.Frame(self.paned_window, style="Card.TFrame", padding="10")
        self.paned_window.add(self.right_pane, weight=2)
        
        self.skills_header_lbl = ttk.Label(self.right_pane, text="Skills", style="Subheader.TLabel")
        self.skills_header_lbl.pack(anchor=tk.W, pady=(0, 10))
        
        # Skills Listbox
        self.skills_listbox = tk.Listbox(
            self.right_pane, 
            bg=self.theme_manager.colors["input_bg"],
            fg=self.theme_manager.colors["input_fg"],
            selectbackground=self.theme_manager.colors["highlight"],
            selectforeground="#FFFFFF",
            font=(self.theme_manager.font_family, self.theme_manager.font_size),
            relief="flat",
            highlightthickness=1,
            highlightcolor=self.theme_manager.colors["border"]
        )
        self.skills_listbox.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        self.skills_listbox.bind("<<ListboxSelect>>", self._on_skill_select)
        

        
        # Add/Edit Skill Controls
        skill_ctrl_frame = ttk.Frame(self.right_pane, style="Card.TFrame")
        skill_ctrl_frame.pack(fill=tk.X, pady=(0, 10))

        # Add workflow input
        self.new_skill_var = tk.StringVar()
        skill_entry = ttk.Entry(skill_ctrl_frame, textvariable=self.new_skill_var)
        skill_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        skill_entry.bind("<Return>", lambda e: self._add_skill())

        ttk.Button(skill_ctrl_frame, text="Add Skill", command=self._add_skill).pack(side=tk.RIGHT)


        # Update workflow
        update_ctrl_frame = ttk.Frame(self.right_pane, style="Card.TFrame")
        update_ctrl_frame.pack(fill=tk.X, pady=(0, 10))

        self.edit_label = ttk.Label(update_ctrl_frame, text="Edit selected skill:", style="Card.TLabel")
        self.edit_label.pack(side=tk.LEFT, padx=(0, 5))

        self.update_skill_var = tk.StringVar()
        self.update_skill_entry = ttk.Entry(update_ctrl_frame, textvariable=self.update_skill_var)
        self.update_skill_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.update_skill_entry.bind("<Return>", lambda e: self._update_skill())

        ttk.Button(update_ctrl_frame, text="Update Skill", command=self._update_skill, style="Outline.TButton").pack(side=tk.RIGHT)

        # Reorder / Delete Controls
        action_frame = ttk.Frame(self.right_pane, style="Card.TFrame")
        action_frame.pack(fill=tk.X)

        ttk.Button(action_frame, text="Move Up", command=self._move_skill_up, style="Outline.TButton").pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(action_frame, text="Move Down", command=self._move_skill_down, style="Outline.TButton").pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(action_frame, text="Remove Skill", command=self._remove_skill, style="Outline.TButton").pack(side=tk.RIGHT)


    def _load_categories(self):
        """Loads categories into the left listbox and selects one by default."""
        # Ensure categories dict exists
        if not hasattr(self.model, "categories") or self.model.categories is None:
            self.model.categories = {}

        # Populate category listbox
        self.cat_listbox.delete(0, tk.END)

        # Keep stable ordering
        categories = list(self.model.categories.keys())
        for cat in categories:
            self.cat_listbox.insert(tk.END, cat)

        # Select existing category if set, otherwise select the first available
        current = self.current_category.get() if hasattr(self.current_category, "get") else ""
        if current and current in self.model.categories:
            idx = categories.index(current)
            self.cat_listbox.selection_clear(0, tk.END)
            self.cat_listbox.selection_set(idx)
            self.current_category.set(current)
            self.skills_header_lbl.config(text=f"Skills in '{current}'")
            self._refresh_skills_view()
            return

        if categories:
            first = categories[0]
            self.current_category.set(first)
            self.cat_listbox.selection_clear(0, tk.END)
            self.cat_listbox.selection_set(0)
            self.skills_header_lbl.config(text=f"Skills in '{first}'")
            self._refresh_skills_view()
        else:
            self.current_category.set("")
            self.skills_header_lbl.config(text="Select a category to view skills")


    def _on_category_select(self, event=None):
        """Updates the skills list when a new category is selected."""
        selection = self.cat_listbox.curselection()
        if selection:
            category = self.cat_listbox.get(selection[0])
            self.current_category.set(category)
            self.skills_header_lbl.config(text=f"Skills in '{category}'")
            self._refresh_skills_view()

    def _refresh_skills_view(self):
        """Refreshes the right pane to show skills for the active category."""
        self.skills_listbox.delete(0, tk.END)
        category = self.current_category.get()
        if category and category in self.model.categories:
            for skill in self.model.categories[category]:
                self.skills_listbox.insert(tk.END, skill)
        else:
            self.skills_header_lbl.config(text="Select a category to view skills")

    def _add_category(self):
        """Adds a new skill category."""
        new_cat = self.new_cat_var.get().strip()
        if new_cat and new_cat not in self.model.categories:
            self.model.categories[new_cat] = []
            self._load_categories()
            self.new_cat_var.set("")
            # Select the newly added category
            idx = self.cat_listbox.get(0, tk.END).index(new_cat)
            self.cat_listbox.selection_clear(0, tk.END)
            self.cat_listbox.selection_set(idx)
            self._on_category_select()

    def _remove_category(self):
        """Removes the selected category and all its skills."""
        selection = self.cat_listbox.curselection()
        if selection:
            category = self.cat_listbox.get(selection[0])
            if messagebox.askyesno("Confirm", f"Remove category '{category}' and all its skills?"):
                del self.model.categories[category]
                self.current_category.set("")
                self._load_categories()

    def _add_skill(self):
        """Adds a new skill to the currently selected category."""
        category = self.current_category.get()
        new_skill = self.new_skill_var.get().strip()
        
        if not category:
            messagebox.showwarning("Warning", "Please select or create a category first.")
            return
            
        if new_skill:
            self.model.add_skill(category, new_skill)
            self._refresh_skills_view()
            self.new_skill_var.set("")

    def _remove_skill(self):
        """Removes the selected skill."""
        category = self.current_category.get()
        selection = self.skills_listbox.curselection()
        
        if category and selection:
            skill = self.skills_listbox.get(selection[0])
            self.model.remove_skill(category, skill)
            self._refresh_skills_view()

    def _move_skill_up(self):
        """Moves the selected skill up in the hierarchy."""
        category = self.current_category.get()
        selection = self.skills_listbox.curselection()
        
        if category and selection:
            idx = selection[0]
            if idx > 0:
                self.model.move_skill_up(category, idx)
                self._refresh_skills_view()
                self.skills_listbox.selection_set(idx - 1)

    def _move_skill_down(self):
        """Moves the selected skill down in the hierarchy."""
        category = self.current_category.get()
        selection = self.skills_listbox.curselection()
        
        if category and selection:
            idx = selection[0]
            if idx < self.skills_listbox.size() - 1:
                self.model.move_skill_down(category, idx)
                self._refresh_skills_view()
                self.skills_listbox.selection_set(idx + 1)

    def _on_skill_select(self, event=None):
        """Populates the edit input when a skill is selected."""
        selection = self.skills_listbox.curselection()
        if not selection:
            return
        idx = selection[0]
        if idx < 0:
            return
        skill = self.skills_listbox.get(idx)
        self.update_skill_var.set(skill)



    def _update_skill(self):
        """Updates the currently selected skill with the value from the edit box."""
        category = self.current_category.get()
        selection = self.skills_listbox.curselection()
        if not category or not selection:
            return

        old_skill = self.skills_listbox.get(selection[0])
        new_skill = self.update_skill_var.get().strip()

        if not new_skill:
            messagebox.showwarning("Warning", "Skill name cannot be empty.")
            return

        self.model.update_skill(category, old_skill, new_skill)
        self._refresh_skills_view()

        # Restore selection to the updated skill
        new_sel_idx = -1
        for i in range(self.skills_listbox.size()):
            if self.skills_listbox.get(i) == new_skill:
                new_sel_idx = i
                break

        if new_sel_idx >= 0:
            self.skills_listbox.selection_set(new_sel_idx)
            self.update_skill_var.set(new_skill)


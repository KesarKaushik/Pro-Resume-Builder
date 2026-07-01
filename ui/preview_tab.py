import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os

from generators.text_generator import ResumeTextGenerator, CoverLetterTextGenerator
from generators.pdf_generator import ResumePDFGenerator, CoverLetterPDFGenerator

class PreviewTab:
    """
    UI Tab for Live Preview of the Resume and Cover Letter.
    Serves as the final review stage and provides export functionalities.
    """
    
    def __init__(self, parent_notebook, resume_model, config, theme_manager):
        self.resume_model = resume_model
        self.config = config
        self.theme_manager = theme_manager
        
        self.frame = ttk.Frame(parent_notebook, padding="10")
        
        self._build_ui()

    def _build_ui(self):
        """Constructs the preview layout, including sub-tabs and control buttons."""
        # Top Control Bar
        control_frame = ttk.Frame(self.frame, style="Card.TFrame", padding="10")
        control_frame.pack(fill=tk.X, side=tk.TOP, pady=(0, 10))
        
        ttk.Label(control_frame, text="Live Preview & Export", style="Subheader.TLabel").pack(side=tk.LEFT)
        
        ttk.Button(control_frame, text="Refresh Preview", command=self.refresh_preview).pack(side=tk.LEFT, padx=(20, 5))
        ttk.Button(control_frame, text="Edit Profile Photo", command=self._open_photo_editor, style="Outline.TButton").pack(side=tk.LEFT, padx=5)
        
        ttk.Button(control_frame, text="Export Resume PDF", command=self._export_resume_pdf).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(control_frame, text="Export Cover Letter PDF", command=self._export_cover_letter_pdf, style="Outline.TButton").pack(side=tk.RIGHT)

        # Preview Area (Sub-Notebook for Resume and Cover Letter)
        self.preview_notebook = ttk.Notebook(self.frame)
        self.preview_notebook.pack(fill=tk.BOTH, expand=True)
        
        # Resume Preview Canvas/Text
        self.resume_preview_frame = ttk.Frame(self.preview_notebook)
        self.preview_notebook.add(self.resume_preview_frame, text="Resume")
        self._setup_text_preview(self.resume_preview_frame, "resume")
        
        # Cover Letter Preview Canvas/Text
        self.cl_preview_frame = ttk.Frame(self.preview_notebook)
        self.preview_notebook.add(self.cl_preview_frame, text="Cover Letter")
        self._setup_text_preview(self.cl_preview_frame, "cover_letter")

    def _setup_text_preview(self, parent_frame, preview_type):
        """Sets up a read-only text widget configured to look like a document page."""
        # Creating a canvas-like background
        container = tk.Frame(parent_frame, bg=self.theme_manager.colors["bg"])
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # The 'Paper' text widget
        text_widget = tk.Text(
            container, 
            wrap=tk.WORD, 
            font=("Courier", 10), # Monospace works best for text-based structural previews
            bg="#FFFFFF", 
            fg="#000000",
            relief="flat",
            padx=40,
            pady=40,
            state=tk.DISABLED
        )
        text_widget.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=text_widget.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        if preview_type == "resume":
            self.resume_text_widget = text_widget
        else:
            self.cl_text_widget = text_widget

    def refresh_preview(self):
        """Updates the text widgets with the latest data from the models."""
        # Update Resume Preview
        resume_text_gen = ResumeTextGenerator(self.resume_model, self.config)
        temp_resume_path = os.path.join(os.path.dirname(self.config.get("export_dir", "exports")), "temp_preview.txt")
        
        try:
            resume_text_gen.generate(temp_resume_path)
            with open(temp_resume_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            self.resume_text_widget.config(state=tk.NORMAL)
            self.resume_text_widget.delete("1.0", tk.END)
            self.resume_text_widget.insert(tk.END, content)
            self.resume_text_widget.config(state=tk.DISABLED)
        except Exception as e:
            print(f"Preview generation error: {e}")
        finally:
            if os.path.exists(temp_resume_path):
                os.remove(temp_resume_path)

        # Update Cover Letter Preview
        cl_text_gen = CoverLetterTextGenerator(self.resume_model.cover_letter, self.resume_model.personal, self.config)
        temp_cl_path = os.path.join(os.path.dirname(self.config.get("export_dir", "exports")), "temp_cl_preview.txt")
        
        try:
            cl_text_gen.generate(temp_cl_path)
            with open(temp_cl_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            self.cl_text_widget.config(state=tk.NORMAL)
            self.cl_text_widget.delete("1.0", tk.END)
            self.cl_text_widget.insert(tk.END, content)
            self.cl_text_widget.config(state=tk.DISABLED)
        except Exception as e:
            print(f"Preview generation error: {e}")
        finally:
            if os.path.exists(temp_cl_path):
                os.remove(temp_cl_path)

    def generate_pdf_export(self, filepath):
        """Called externally (e.g., from Menu) or internally to generate the Resume PDF."""
        generator = ResumePDFGenerator(self.resume_model, self.config)
        generator.generate(filepath)

    def _export_resume_pdf(self):
        """Handles the internal button click for Resume PDF export."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".pdf", 
            initialfile="My_Resume.pdf",
            title="Export Resume as PDF",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if filepath:
            try:
                self.generate_pdf_export(filepath)
                messagebox.showinfo("Success", f"Resume exported successfully to\n{filepath}", parent=self.frame)
            except Exception as e:
                messagebox.showerror("Export Error", f"An error occurred:\n{str(e)}", parent=self.frame)

    def _export_cover_letter_pdf(self):
        """Handles the internal button click for Cover Letter PDF export."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".pdf", 
            initialfile="Cover_Letter.pdf",
            title="Export Cover Letter as PDF",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if filepath:
            try:
                generator = CoverLetterPDFGenerator(self.resume_model.cover_letter, self.resume_model.personal, self.config)
                generator.generate(filepath)
                messagebox.showinfo("Success", f"Cover Letter exported successfully to\n{filepath}", parent=self.frame)
            except Exception as e:
                messagebox.showerror("Export Error", f"An error occurred:\n{str(e)}", parent=self.frame)

    def _open_photo_editor(self):
        """Launches the Photo Editor module in a top-level window."""
        try:
            from ui.photo_editor import PhotoEditorWindow
            if not self.resume_model.personal.photo_path or not os.path.exists(self.resume_model.personal.photo_path):
                messagebox.showwarning("No Photo", "Please select a profile photo in the Personal tab first.", parent=self.frame)
                return
                
            editor = PhotoEditorWindow(self.frame, self.resume_model.personal.photo_path, self.theme_manager)
            self.frame.wait_window(editor.window)
            # Upon closing editor, refresh the preview
            self.refresh_preview()
        except ImportError:
            messagebox.showerror("Module Error", "Photo Editor module is not available.", parent=self.frame)
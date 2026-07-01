import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk, ImageOps
import os
from utils.helpers import Helpers

class PhotoEditorWindow:
    """A modal window for cropping and applying filters to the profile photo."""
    
    def __init__(self, parent, photo_path, theme_manager):
        self.parent = parent
        self.photo_path = photo_path
        self.theme_manager = theme_manager
        
        self.window = tk.Toplevel(parent)
        self.window.title("Edit Profile Photo")
        self.window.geometry("600x700")
        self.window.transient(parent)
        self.window.grab_set() # Make it modal
        
        self.window.configure(bg=self.theme_manager.colors["bg"])
        
        # State variables
        self.apply_bw_var = tk.BooleanVar(value=False)
        self.crop_box = None
        self.start_x = None
        self.start_y = None
        self.rect_id = None
        
        # Load Original Image
        try:
            self.original_image = Image.open(self.photo_path)
            if self.original_image.mode in ('RGBA', 'P'):
                self.original_image = self.original_image.convert('RGB')
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}", parent=self.window)
            self.window.destroy()
            return
            
        self._build_ui()
        self._display_image()

    def _build_ui(self):
        """Constructs the editor layout."""
        # Top Toolbar
        toolbar = ttk.Frame(self.window, style="Card.TFrame", padding="10")
        toolbar.pack(fill=tk.X, side=tk.TOP)
        
        ttk.Label(toolbar, text="Photo Editor", style="Subheader.TLabel").pack(side=tk.LEFT)
        
        # Canvas Area for Image Display
        self.canvas_frame = ttk.Frame(self.window, padding="10")
        self.canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(self.canvas_frame, bg="#333333", cursor="cross")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Bind mouse events for cropping
        self.canvas.bind("<ButtonPress-1>", self._on_button_press)
        self.canvas.bind("<B1-Motion>", self._on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self._on_button_release)

        # Bottom Control Panel
        control_frame = ttk.Frame(self.window, style="Card.TFrame", padding="15")
        control_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Filters
        ttk.Checkbutton(
            control_frame, 
            text="Apply Black & White Filter", 
            variable=self.apply_bw_var, 
            command=self._display_image
        ).pack(side=tk.LEFT, padx=(0, 20))
        
        ttk.Button(control_frame, text="Reset Crop", command=self._reset_crop, style="Outline.TButton").pack(side=tk.LEFT)
        
        # Save/Cancel
        ttk.Button(control_frame, text="Save Changes", command=self._save_changes).pack(side=tk.RIGHT)
        ttk.Button(control_frame, text="Cancel", command=self.window.destroy, style="Outline.TButton").pack(side=tk.RIGHT, padx=5)

    def _display_image(self):
        """Renders the image on the canvas, applying filters if necessary."""
        self.display_image = self.original_image.copy()
        
        if self.apply_bw_var.get():
            self.display_image = ImageOps.grayscale(self.display_image)
            
        # Resize image to fit canvas while maintaining aspect ratio
        self.window.update_idletasks() # Ensure canvas dimensions are calculated
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        # Fallback dimensions if window hasn't fully rendered
        if canvas_width <= 1 or canvas_height <= 1:
            canvas_width, canvas_height = 560, 500 
            
        self.display_image.thumbnail((canvas_width, canvas_height), Image.Resampling.LANCZOS)
        
        self.tk_image = ImageTk.PhotoImage(self.display_image)
        
        # Center image on canvas
        self.img_x = (canvas_width - self.tk_image.width()) // 2
        self.img_y = (canvas_height - self.tk_image.height()) // 2
        
        self.canvas.delete("all")
        self.canvas.create_image(self.img_x, self.img_y, anchor="nw", image=self.tk_image)
        
        # Redraw crop rectangle if it exists
        if self.crop_box and len(self.crop_box) == 4:
            self.rect_id = self.canvas.create_rectangle(
                self.crop_box[0], self.crop_box[1], self.crop_box[2], self.crop_box[3],
                outline="red", width=2, dash=(4, 4)
            )

    def _on_button_press(self, event):
        """Starts the cropping rectangle."""
        self.start_x = event.x
        self.start_y = event.y
        if self.rect_id:
            self.canvas.delete(self.rect_id)
        self.rect_id = self.canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline="red", width=2, dash=(4, 4))

    def _on_move_press(self, event):
        """Expands the cropping rectangle."""
        curX, curY = (event.x, event.y)
        # Constrain to image boundaries
        curX = max(self.img_x, min(curX, self.img_x + self.tk_image.width()))
        curY = max(self.img_y, min(curY, self.img_y + self.tk_image.height()))
        self.canvas.coords(self.rect_id, self.start_x, self.start_y, curX, curY)

    def _on_button_release(self, event):
        """Finalizes the cropping rectangle coordinates."""
        end_x, end_y = (event.x, event.y)
        
        # Ensure coordinates are within image bounds
        end_x = max(self.img_x, min(end_x, self.img_x + self.tk_image.width()))
        end_y = max(self.img_y, min(end_y, self.img_y + self.tk_image.height()))
        start_x_bound = max(self.img_x, min(self.start_x, self.img_x + self.tk_image.width()))
        start_y_bound = max(self.img_y, min(self.start_y, self.img_y + self.tk_image.height()))
        
        # Sort coordinates to get standard (left, top, right, bottom)
        left = min(start_x_bound, end_x)
        top = min(start_y_bound, end_y)
        right = max(start_x_bound, end_x)
        bottom = max(start_y_bound, end_y)
        
        # Only save if it's an actual area (not a click)
        if right - left > 10 and bottom - top > 10:
            self.crop_box = (left, top, right, bottom)
        else:
            self._reset_crop()

    def _reset_crop(self):
        """Clears the cropping selection."""
        self.crop_box = None
        if self.rect_id:
            self.canvas.delete(self.rect_id)
            self.rect_id = None

    def _save_changes(self):
        """Calculates actual image coordinates and processes the save operation."""
        actual_crop = None
        
        if self.crop_box:
            # Map canvas coordinates back to actual image scale
            scale_x = self.original_image.width / self.tk_image.width()
            scale_y = self.original_image.height / self.tk_image.height()
            
            c_left, c_top, c_right, c_bottom = self.crop_box
            
            # Remove canvas offset
            c_left -= self.img_x
            c_right -= self.img_x
            c_top -= self.img_y
            c_bottom -= self.img_y
            
            actual_crop = (
                int(c_left * scale_x),
                int(c_top * scale_y),
                int(c_right * scale_x),
                int(c_bottom * scale_y)
            )

        # We overwrite the original path, or create a 'processed' version in the exports folder
        export_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports")
        os.makedirs(export_dir, exist_ok=True)
        output_path = os.path.join(export_dir, "profile_processed.jpg")
        
        success = Helpers.process_profile_photo(
            self.photo_path, 
            output_path, 
            crop_box=actual_crop, 
            apply_bw=self.apply_bw_var.get()
        )
        
        if success:
            messagebox.showinfo("Success", "Photo updated successfully!", parent=self.window)
            self.window.destroy()
        else:
            messagebox.showerror("Error", "Failed to save processed photo.", parent=self.window)
import os
import sys
from PIL import Image, ImageOps

class Helpers:
    """General utility methods for the application."""

    @staticmethod
    def get_resource_path(relative_path: str) -> str:
        """
        Get the absolute path to a resource.
        Ensures assets load correctly both in standard Python execution and 
        when bundled into an executable via PyInstaller.
        """
        try:
            # PyInstaller creates a temporary folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except AttributeError:
            # Go up one level from 'utils' to the root directory
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            
        return os.path.join(base_path, relative_path)

    @staticmethod
    def process_profile_photo(input_path: str, output_path: str, crop_box: tuple = None, apply_bw: bool = False) -> bool:
        """
        Processes a profile photo based on user edits from the UI.
        
        Args:
            input_path: Source file path.
            output_path: Destination file path.
            crop_box: Tuple of (left, upper, right, lower) defining the crop area.
            apply_bw: Boolean to convert the image to black & white.
            
        Returns:
            True if image was processed and saved successfully, False otherwise.
        """
        try:
            with Image.open(input_path) as img:
                # Ensure image is in RGB mode (prevents errors with transparent PNGs)
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                    
                if crop_box:
                    # crop_box should be mapped to the actual image dimensions
                    img = img.crop(crop_box)
                    
                if apply_bw:
                    img = ImageOps.grayscale(img)
                    
                # Downscale for optimal PDF embedding to prevent massive file sizes
                img.thumbnail((300, 300), Image.Resampling.LANCZOS)
                
                # Ensure the export directory exists
                os.makedirs(os.path.dirname(output_path), exist_ok=True)
                
                img.save(output_path, format='JPEG', quality=95)
                return True
                
        except Exception as e:
            print(f"Error processing profile photo: {e}")
            return False

    @staticmethod
    def format_date_range(start_date: str, end_date: str) -> str:
        """
        Safely formats a date range for display or export, handling empty values.
        """
        s = start_date.strip() if start_date else ""
        e = end_date.strip() if end_date else ""
        
        if s and e:
            return f"{s} - {e}"
        elif s:
            return f"{s} - Present"
        elif e:
            return f"Ending {e}"
        return ""
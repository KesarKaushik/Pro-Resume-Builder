import tkinter as tk
import ctypes
import platform

from ui.app import ResumeApp

def enable_high_dpi_awareness():
    """
    Attempts to enable high-DPI awareness on Windows to prevent blurry text and UI elements.
    Silently fails on non-Windows platforms or older Windows versions.
    """
    if platform.system() == "Windows":
        try:
            # Try Windows 10+ DPI awareness first
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                # Fallback to older Windows DPI awareness
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass

def main():
    """Initializes and runs the Pro-Resume-Builder application."""
    # Enable crisp rendering on high-resolution displays
    enable_high_dpi_awareness()
    
    # Initialize the core Tkinter instance
    root = tk.Tk()
    
    # Hide the main window initially (the splash screen in App will handle visibility)
    root.withdraw()
    
    # Instantiate the main application controller
    app = ResumeApp(root)
    
    # Start the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    print("Test :App is trying to start...")
    main()